"""Reusable architecture from the original Kaggle notebook."""
import math
import torch
from torch import nn


class PLR(nn.Module):
    """Periodic-Linear numeric embedding (learned Fourier frequencies per feature)."""
    def __init__(self, nfeat, k, d, sigma=0.5):
        super().__init__()
        self.f = nn.Parameter(torch.randn(nfeat, k) * sigma)
        self.w = nn.Parameter(torch.randn(nfeat, 2 * k, d) / math.sqrt(2 * k))
        self.b = nn.Parameter(torch.zeros(nfeat, d))
    def forward(self, x):
        z = 2 * math.pi * x.unsqueeze(-1) * self.f.unsqueeze(0)
        z = torch.cat([torch.sin(z), torch.cos(z)], -1)
        return torch.einsum('bfk,fkd->bfd', z, self.w) + self.b


class LookupTransformer(nn.Module):
    def __init__(self, totv, ncat, nder, d=128, k=24, layers=4, heads=8, drop=0.1):
        super().__init__()
        self.emb = nn.Embedding(totv, d)          # <- the learned lookup tables
        nn.init.normal_(self.emb.weight, std=0.02)
        self.plr_c = PLR(ncat, k, d)
        self.plr_d = PLR(nder, k, d)
        self.cls = nn.Parameter(torch.zeros(1, 1, d))
        self.pos = nn.Parameter(torch.randn(1, 1 + ncat + nder, d) * 0.02)
        self.edrop = nn.Dropout(drop)
        enc = nn.TransformerEncoderLayer(d, heads, d * 2, drop, activation='gelu',
                                         batch_first=True, norm_first=True)
        self.tr = nn.TransformerEncoder(enc, layers)
        self.head = nn.Sequential(nn.LayerNorm(d), nn.Linear(d, d), nn.GELU(),
                                  nn.Dropout(drop), nn.Linear(d, 1))
    def forward(self, idx, cn, cm, dn, dm):
        B = idx.shape[0]
        tok_c = self.emb(idx) + self.plr_c(cn) * (1 - cm).unsqueeze(-1)
        tok_d = self.plr_d(dn) * (1 - dm).unsqueeze(-1)
        t = torch.cat([self.cls.expand(B, -1, -1), tok_c, tok_d], 1) + self.pos
        return self.head(self.tr(self.edrop(t))[:, 0]).squeeze(-1)


