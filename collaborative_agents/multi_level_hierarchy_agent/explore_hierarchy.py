from agent import (
    root_agent,
    academic_coordinator,
    operations_coordinator,
    course_agent,
    career_agent,
    refund_agent,
    payment_agent
)


# --------------------------------------------------
# 1. Printing the entire agent hierarchy
# --------------------------------------------------

def print_hierarchy(agent, level=0):
    print("    " * level + agent.name)

    for sub_agent in agent.sub_agents:
        print_hierarchy(sub_agent, level + 1)

print_hierarchy(root_agent)


# --------------------------------------------------
# 2. Finding an agent by name
# --------------------------------------------------

agent = root_agent.find_agent("refund_agent")
print(agent.name)
print(agent.description)

# Searching for a non-existent agent
print(root_agent.find_agent("unknown_agent"))

# Searching outside the current subtree
print(academic_coordinator.find_agent("refund_agent"))


# --------------------------------------------------
# 3. Accessing sub-agents
# --------------------------------------------------

# Accessing sub-agents of the root agent
for agent in root_agent.sub_agents:
    print(agent.name)

# Accessing sub-agents of an intermediate agent
for agent in operations_coordinator.sub_agents:
    print(agent.name)

# Accessing sub-agents of a leaf agent
print(refund_agent.sub_agents)


# --------------------------------------------------
# 4. Accessing the parent agent
# --------------------------------------------------

print(refund_agent.parent_agent.name)

print(operations_coordinator.parent_agent.name)

# Accessing the parent of the root agent
print(root_agent.parent_agent)


# --------------------------------------------------
# 5. Accessing the root agent
# --------------------------------------------------

print(refund_agent.root_agent.name)

print(academic_coordinator.root_agent.name)

print(root_agent.root_agent.name)