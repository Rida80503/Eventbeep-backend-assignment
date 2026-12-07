
from jobfeed.feed import load, search

jobs = load("data/jobs.json")

# Test 1: Default search (freshers only)
results = search(jobs)
print("Default fresher results:", len(results))

# Test 2: Search by city
results = search(jobs, city="Pune")
print("Pune results:", len(results))

# Test 3: Search by role
results = search(jobs, role_contains="analyst")
print("Analyst results:", len(results))

# Test 4: City + role
results = search(
    jobs,
    city="Bangalore",
    role_contains="developer"
)
print("Bangalore developer results:", len(results))

# Test 5: Include experienced jobs
results = search(jobs, fresher_only=False)
print("All jobs:", len(results))
