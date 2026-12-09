"""CLIP-style InfoNCE with identity-aware positives (IRRA / TBPS-CLIP style)."""

from __future__ import annotations

import torch
import torch.nn.functional as F


def positive_mask(person_ids: torch.Tensor, groups: torch.Tensor | None = None) -> torch.Tensor:
    """(B, B) bool: same person_id, or same group id (>= 0; -1 = no group)."""

    ids = person_ids.view(-1, 1)
    mask = ids.eq(ids.T)
    if groups is not None:
        g = groups.view(-1, 1)
        mask = mask | (g.eq(g.T) & (g >= 0) & (g.T >= 0))
    return mask


def identity_infonce(
    image_features: torch.Tensor,
    text_features: torch.Tensor,
    person_ids: torch.Tensor,
    *,
    logit_scale: torch.Tensor | float = 100.0,
    groups: torch.Tensor | None = None,
) -> torch.Tensor:
    """Symmetric InfoNCE where any same-``person_id`` pair is a positive.

    ``image_features`` and ``text_features`` are ``(B, D)`` (not necessarily
    normalised). ``person_ids`` is ``(B,)`` integer or string-mapped ids.
    """

    if image_features.shape != text_features.shape:
        raise ValueError(
            f"image/text feature shapes differ: {tuple(image_features.shape)} vs "
            f"{tuple(text_features.shape)}"
        )
    if person_ids.shape[0] != image_features.shape[0]:
        raise ValueError("person_ids length must match the batch")

    image = F.normalize(image_features.float(), dim=-1)
    text = F.normalize(text_features.float(), dim=-1)
    if isinstance(logit_scale, torch.Tensor):
        scale = logit_scale.float().exp().clamp(max=100.0)
    else:
        scale = torch.tensor(float(logit_scale), device=image.device, dtype=image.dtype)

    logits_i2t = scale * (image @ text.T)
    logits_t2i = logits_i2t.T
    # Positive mask: same identity (or same action group), including the diagonal.
    positives = positive_mask(person_ids, groups).to(dtype=logits_i2t.dtype)
    # Soft targets: uniform over positives in the batch.
    targets = positives / positives.sum(dim=1, keepdim=True).clamp_min(1.0)
    loss_i2t = _soft_cross_entropy(logits_i2t, targets)
    loss_t2i = _soft_cross_entropy(logits_t2i, targets)
    return 0.5 * (loss_i2t + loss_t2i)


def distill_loss(
    student_image: torch.Tensor,
    student_text: torch.Tensor,
    teacher_image: torch.Tensor,
    teacher_text: torch.Tensor,
    *,
    logit_scale: torch.Tensor | float = 100.0,
) -> torch.Tensor:
    """Match the teacher's embeddings (cosine) and its in-batch text→image ranking (KL)."""

    s_img = F.normalize(student_image.float(), dim=-1)
    s_txt = F.normalize(student_text.float(), dim=-1)
    t_img = F.normalize(teacher_image.float(), dim=-1)
    t_txt = F.normalize(teacher_text.float(), dim=-1)
    cosine = (1 - (s_img * t_img).sum(-1)).mean() + (1 - (s_txt * t_txt).sum(-1)).mean()
    if isinstance(logit_scale, torch.Tensor):
        scale = logit_scale.float().exp().clamp(max=100.0)
    else:
        scale = float(logit_scale)
    teacher_probs = F.softmax(scale * (t_txt @ t_img.T), dim=-1)
    student_logp = F.log_softmax(scale * (s_txt @ s_img.T), dim=-1)
    kl = F.kl_div(student_logp, teacher_probs, reduction="batchmean")
    return cosine + kl


def sdm_loss(
    image_features: torch.Tensor,
    text_features: torch.Tensor,
    person_ids: torch.Tensor,
    *,
    logit_scale: torch.Tensor | float = 50.0,
    eps: float = 1e-8,
    groups: torch.Tensor | None = None,
) -> torch.Tensor:
    """Similarity Distribution Matching (IRRA, Jiang & Ye, CVPR 2023).

    KL(p || q) with p = softmax over in-batch similarities and q = the
    normalised same-identity label distribution, in both directions. It is the
    reverse KL of ``identity_infonce`` and pushes harder on wrong-identity
    mass, which IRRA found worth several Rank-1 points over plain ITC.
    """

    image = F.normalize(image_features.float(), dim=-1)
    text = F.normalize(text_features.float(), dim=-1)
    if isinstance(logit_scale, torch.Tensor):
        scale = logit_scale.float().exp().clamp(max=100.0)
    else:
        scale = float(logit_scale)
    labels = positive_mask(person_ids, groups).float()
    q = labels / labels.sum(dim=1, keepdim=True)
    t2i = scale * (text @ image.T)
    i2t = t2i.T
    loss = 0.0
    for logits in (i2t, t2i):
        p = F.softmax(logits, dim=1)
        loss = loss + (p * (F.log_softmax(logits, dim=1) - torch.log(q + eps))).sum(dim=1).mean()
    return loss


class IdentityHead(torch.nn.Module):
    """Shared identity classifier on image and text embeddings (IRRA/CMPM "ID loss")."""

    def __init__(self, dim: int, num_ids: int) -> None:
        super().__init__()
        self.fc = torch.nn.Linear(dim, num_ids, bias=False)
        torch.nn.init.normal_(self.fc.weight, std=0.001)

    def forward(self, image_features: torch.Tensor, text_features: torch.Tensor, person_ids: torch.Tensor):
        logits_i = self.fc(image_features.float())
        logits_t = self.fc(text_features.float())
        return 0.5 * (F.cross_entropy(logits_i, person_ids) + F.cross_entropy(logits_t, person_ids))


def _soft_cross_entropy(logits: torch.Tensor, targets: torch.Tensor) -> torch.Tensor:
    log_probs = F.log_softmax(logits, dim=-1)
    return -(targets * log_probs).sum(dim=-1).mean()
