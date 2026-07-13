"""The 5-phase learning roadmap: pure data plus one print function.

Keeping the phases as plain data (a list of tuples) instead of one big
print statement means other code can reuse it later -- for example, the
`log` command validates that a phase number is between 1 and len(PHASES).
"""

# Each phase is (title, what you build, what you read).
PHASES = [
    ("Foundations you can trust", "small Python CLI tools", "Pragmatic Programmer"),
    ("A real backend service", "FastAPI + SQLite", "Pragmatic Programmer (testing)"),
    ("Data that scales", "PostgreSQL, modeling, caching", "Designing Data-Intensive Apps"),
    ("Split into services", "services + gateway + queue", "Building Microservices"),
    ("Ship to the cloud", "Docker, deploy, CI/CD", "Building Microservices + DDIA"),
]


def show():
    print("The 5-phase roadmap")
    print("=" * 60)
    # enumerate(..., start=1) gives us 1-based phase numbers without
    # having to store the number inside each tuple.
    for number, (title, focus, book) in enumerate(PHASES, start=1):
        print(f"Phase {number}: {title}")
        print(f"   build: {focus}")
        print(f"   read:  {book}")
