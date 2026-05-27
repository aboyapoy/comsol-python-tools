import mph


PORT = 2036
VERSION = "6.3"


def tags(java_node):
    return list(java_node.tags())


def get_feature(feature_container, tag):
    if hasattr(feature_container, "get"):
        return feature_container.get(tag)
    return feature_container(tag)


def print_feature_tree(title, feature_container) -> None:
    print(title)
    for tag in tags(feature_container):
        feature = get_feature(feature_container, tag)
        print(f"  {tag}: {feature.label()} [{feature.getType()}]")


def main() -> None:
    client = mph.Client(version=VERSION, port=PORT)
    model = client.models()[0]
    java = model.java
    component = java.component("comp1")

    print(f"Model: {model.name()}")
    print(f"File: {model.file()}")
    print(f"Version: {model.version()}")
    print(f"Modules: {', '.join(model.modules())}")
    print()

    print("Parameters")
    for name, value in model.parameters().items():
        description = model.descriptions().get(name, "")
        suffix = f"  # {description}" if description else ""
        print(f"  {name} = {value}{suffix}")
    print()

    print("Components")
    for tag in tags(java.component()):
        node = java.component(tag)
        print(f"  {tag}: {node.label()}")
    print()

    print_feature_tree("Geometry features", component.geom("geom1").feature())
    print()
    print_feature_tree("Mesh features", component.mesh("mesh1").feature())
    print()

    print("Physics")
    for physics_tag in tags(component.physics()):
        physics = component.physics(physics_tag)
        print(f"  {physics_tag}: {physics.label()} [{physics.getType()}]")
        for feature_tag in tags(physics.feature()):
            feature = physics.feature(feature_tag)
            print(f"    {feature_tag}: {feature.label()} [{feature.getType()}]")
    print()

    print("Studies")
    for study_tag in tags(java.study()):
        study = java.study(study_tag)
        print(f"  {study_tag}: {study.label()}")
        for feature_tag in tags(study.feature()):
            feature = study.feature(feature_tag)
            print(f"    {feature_tag}: {feature.label()} [{feature.getType()}]")
    print()

    print("Solutions")
    for solution_tag in tags(java.sol()):
        solution = java.sol(solution_tag)
        print(f"  {solution_tag}: {solution.label()}")
        for feature_tag in tags(solution.feature()):
            feature = solution.feature(feature_tag)
            print(f"    {feature_tag}: {feature.label()} [{feature.getType()}]")
    print()

    print("Problems")
    problems = model.problems()
    if not problems:
        print("  None")
        return

    for index, problem in enumerate(problems, start=1):
        print(f"  {index}. {problem['message']}")
        node = problem.get("node")
        if node:
            print(f"     Node: {node}")
        selection = problem.get("selection")
        if selection:
            print(f"     Selection: {selection}")


if __name__ == "__main__":
    main()
