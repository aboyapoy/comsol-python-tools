import mph


PORT = 2036
VERSION = "6.3"


def main() -> None:
    client = mph.Client(version=VERSION, port=PORT)
    models = client.models()

    print(f"Connected to COMSOL Server on port {PORT}.")
    print(f"Loaded models: {len(models)}")

    for index, model in enumerate(models, start=1):
        print(f"{index}. {model.name()}")

    if not models:
        print("Open the model from the COMSOL GUI after connecting to this server.")
        return

    model = models[0]
    print(f"Active model: {model.name()}")


if __name__ == "__main__":
    main()
