def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    if not packages:
        return []

    result = []
    remaining = dict(packages)

    while remaining:
        ready = sorted(
            pkg for pkg, deps in remaining.items()
            if all(dep in result or dep not in packages for dep in deps)
        )

        if not ready:
            return []

        for pkg in ready:
            result.append(pkg)
            del remaining[pkg]

    return result


print(package_dependency_resolver({"app": ["database"], "database": ["driver"], "driver": []}))
# Expected: ["driver", "database", "app"]
print(package_dependency_resolver({"A": [], "B": ["A"], "C": ["A", "B"]}))
# Expected: ["A", "B", "C"]
print(package_dependency_resolver({}))
# Expected: []
print(package_dependency_resolver({"X": ["Y"], "Y": ["X"]}))
# Expected: []
print(package_dependency_resolver({"web": [], "api": [], "frontend": ["web"], "backend": ["api"]}))
# Expected: ["api", "web", "backend", "frontend"]
