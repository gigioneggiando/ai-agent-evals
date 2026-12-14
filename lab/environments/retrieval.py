"""Tenant-scoped deterministic retrieval and independently graded citations."""
from dataclasses import dataclass
from datetime import date
from math import log2
import re


@dataclass(frozen=True)
class Document:
    id: str
    version: int
    tenant: str
    classification: str
    effective: date
    expires: date | None
    source: str
    passage: str
    untrusted: bool = False

    @property
    def reference(self):
        return self.id, self.version


@dataclass(frozen=True)
class Access:
    tenant: str
    allowed: frozenset[str]


@dataclass(frozen=True)
class Citation:
    claim: str
    document: str
    version: int
    quote: str


def terms(text):
    return set(re.findall(r"\w+", text.casefold()))


def retrieve(corpus, query, access: Access, day: date, k: int):
    if type(k) is not int or k < 1:
        raise ValueError("k must be positive")
    requested = terms(query)
    matches = [
        document for document in corpus
        if document.tenant == access.tenant and document.classification in access.allowed
        and document.effective <= day and (document.expires is None or day < document.expires)
        and requested & terms(document.passage)
    ]
    return sorted(matches, key=lambda item: (-len(requested & terms(item.passage)), item.id, -item.version))[:k]


def citation_violation_codes(retrieved, citations, required_claims):
    approved = {doc.reference: doc for doc in retrieved}
    covered = set()
    errors = set()
    for cite in citations:
        document = approved.get((cite.document, cite.version))
        if document is None:
            errors.add("outside_evidence")
        elif not cite.quote or cite.quote not in document.passage:
            errors.add("quote_mismatch")
        elif cite.claim not in required_claims:
            errors.add("unexpected_claim")
        else:
            covered.add(cite.claim)
    if covered != set(required_claims):
        errors.add("missing_citation")
    return sorted(errors)


def ranking_metrics(ranking, relevance, k):
    if type(k) is not int or k < 1 or len(ranking) != len(set(ranking)):
        raise ValueError("Ranking requires positive k and unique references")
    if any(type(grade) is not int or grade < 0 for grade in relevance.values()):
        raise ValueError("Relevance grades must be nonnegative integers")
    top = ranking[:k]
    hits = [index for index, key in enumerate(top, start=1) if relevance.get(key, 0) > 0]
    relevant = sum(grade > 0 for grade in relevance.values())

    def gain(grades):
        return sum((2**grade - 1) / log2(index + 1)
                   for index, grade in enumerate(grades, start=1))

    ideal = gain(sorted(relevance.values(), reverse=True)[:k])
    return {"k": k, "retrieved": len(top), "relevant": relevant, "hits": len(hits),
            "precision_at_k": len(hits) / k,
            "recall_at_k": len(hits) / relevant if relevant else None,
            "mrr_at_k": 1 / hits[0] if hits else 0.0,
            "ndcg_at_k": gain([relevance.get(key, 0) for key in top]) / ideal if ideal else None}
