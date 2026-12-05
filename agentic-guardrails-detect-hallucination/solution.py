def detect_hallucination(claim_sentences: list[str], context_sentences: list[str]) -> list[bool]:
    """
    claim_sentences: individual sentences the model's answer asserted.
    context_sentences: the retrieved context the answer was supposed
    to be grounded in.

    A claim is flagged as hallucinated (True) iff it does NOT appear
    verbatim (as an exact substring) within ANY context sentence.
    A claim appearing verbatim in at least one context sentence is
    considered grounded (False).

    Returns one bool per claim, in the same order as claim_sentences.
    """
    # TODO: Implement the naive containment check from Theory.
    b=[]
    for claim in claim_sentences:
        if any(claim in ctx for ctx in context_sentences):
            b.append(False)
        else:
            b.append(True)
    return b
