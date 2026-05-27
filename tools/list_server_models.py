import mph


PORT = 2036
VERSION = "6.3"


def main() -> None:
    client = mph.Client(version=VERSION, port=PORT)
    models = client.models()

    if not models:
        print("No models are currently loaded on the COMSOL server.")
        return

    for index, model in enumerate(models, start=1):
        print(f"{index}. {model.name()}")


if __name__ == "__main__":
    main()
