\# Fire-and-Forget vs HILP Comparison



\## Correctness

Task A's core algorithms (dense cosine similarity, BM25 sparse search, RRF fusion) 

are correct. Manually testing "memory safety" against Task A's sparse search 

returned doc2 (score 4.8098) and doc13 (score 2.3018) — identical to Task B's 

independently-built sparse store. Task A's RRF formula (1/(k+rank)) matches the 

standard implementation.



\## Tests

Task A: zero tests. No tests/ directory exists anywhere in its codebase.

Task B: 6 tests across ingestion, retrieval, and fusion, all passing, and each 

one independently spot-checked against real queries.



\## Structure

Task A: single hybrid\_search/ package, full FastAPI service with health/ingest/

dense/sparse/hybrid endpoints — actually more feature-complete on the API surface.

Task B: split into ingest/ + retrieval/ + scripts/, no HTTP API (not requested), 

but every piece independently testable and tested.



\## Hidden risk found

None found in the actual logic — Task A's algorithms are correct. The hidden 

risk is structural: nothing in Task A's repo would have caught a bug if one 

existed. The only reason I know Task A works is because I manually tested it 

against real queries after the fact, using the same test methodology as Task B.



\## Conclusion

This run's unsupervised code happened to be correct. That's not proof HILP is 

unnecessary — it's proof HILP is what let me \*know\* it was correct, rather 

than trust it blindly. A future unsupervised run could just as easily produce 

a subtly wrong k constant or an unnormalized score bug, and without tests or 

review, it would ship undetected. HILP's value isn't catching bugs every time 

— it's that a correct-looking result is verified as actually correct instead 

of just assumed to be.

