from collections import deque

# Step 1: Initialize
application_inbox = deque()
processed_history = []

# Step 2: Ingest Data
startup_names = [" TechCorp ", "bio-gen", "  NovaTech  ", "sky-Fi "]

for name in startup_names:
    clean_name = name.strip().lower()
    application_inbox.append(clean_name)

print(f"Applications in inbox: {list(application_inbox)}\n")

# Step 3: Process (FIFO)
while application_inbox:
    item = application_inbox.popleft()
    print(f"Approving: {item}")
    processed_history.append(item)

# Step 4: Undo (LIFO)
print(f"\nAll processed. Simulating a mistake...")
last_approved = processed_history.pop()
print(f"Reverting approval for: {last_approved}")

print(f"\nFinal processed history: {processed_history}")
