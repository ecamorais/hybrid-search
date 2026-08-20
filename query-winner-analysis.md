\# Per-Query Winner Analysis



| Query | Winner | Notes |

|---|---|---|

| memory safety without garbage collector | Tie (all 3 agree) | Direct keyword overlap |

| sourdough starter | Tie (all 3 agree) | Direct keyword overlap |

| combining keyword and vector search | Tie (all 3 agree) | doc18 dominates all signals |

| collapsed stellar core... | Tie (all 3 agree) | Paraphrase, but partial word overlap saved sparse |

| browning meat with high heat | Tie (all 3 agree) | |

| venomous predator | \*\*Dense/Hybrid win\*\* | Sparse scored 0.000 — zero keyword overlap; dense correctly found doc3 via meaning; hybrid preserved dense's correct answer |

| readable dynamically typed language | Tie (all 3 agree) | |

| octopus solving puzzles | Tie (all 3 agree) | |

| wolf pack social behavior | Tie (all 3 agree) | |

| coral reef polyps building structure | Tie (all 3 agree) | |

| event horizon light cannot escape | Tie (all 3 agree) | |

| sleep and memory consolidation | Tie (all 3 agree) | Sparse's #2 (doc2, Rust) is a worse pick than dense's #2 (doc7) — shallow keyword match on "memory" alone |

| aerobic exercise strengthens the heart | Tie (all 3 agree) | |

| event-driven non-blocking server runtime | Tie (all 3 agree) | |

| content-addressable version control | Tie (all 3 agree) | |



\## Conclusion

Most queries in this small 20-doc corpus had enough vocabulary overlap that 

sparse, dense, and hybrid all agreed. The one clean case where they diverged 

("venomous predator") showed exactly the textbook failure mode: BM25 returns 

a meaningless zero-score tie when there's no literal word overlap, while 

dense correctly identifies the semantic match — and hybrid successfully 

preserves that correct answer rather than being dragged down by sparse's 

failure. This is a small-scale but real confirmation of why hybrid search 

exists: it doesn't need both retrievers to agree, it needs at least one to 

be right.

