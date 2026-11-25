from collections import deque

def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    if not packages:
        return []

    keys = set(packages.keys())
    in_degree = {pkg: 0 for pkg in keys}
    graph = {pkg: [] for pkg in keys}

    for pkg, deps in packages.items():
        for dep in deps:
            if dep in keys:
                graph[dep].append(pkg)
                in_degree[pkg] += 1

    zero_nodes = [pkg for pkg in keys if in_degree[pkg] == 0]
    zero_nodes.sort()

    queue = deque(zero_nodes)
    result = []

    while queue:
        node = queue.popleft()
        result.append(node)
        for dependent in graph[node]:
            in_degree[dependent] -= 1
            if in_degree[dependent] == 0:
                queue.append(dependent)

    if len(result) != len(keys):
        return []

    return result


print(package_dependency_resolver({"app": ["database"], "database": ["driver"], "driver": []}))  # Expected: ["driver", "database", "app"]
print(package_dependency_resolver({"A": [], "B": ["A"], "C": ["A", "B"]}))  # Expected: ["A", "B", "C"]
print(package_dependency_resolver({}))  # Expected: []
print(package_dependency_resolver({"X": ["Y"], "Y": ["X"]}))  # Expected: []
print(package_dependency_resolver({"web": [], "api": [], "frontend": ["web"], "backend": ["api"]}))  # Expected: ["api", "web", "backend", "frontend"]