import mph


PORT = 2036
VERSION = "6.3"


def main() -> None:
    client = mph.Client(version=VERSION, port=PORT)
    models = list(client.models())

    for model in models:
        print(f"Removing model from server memory: {model.name()}")
        client.remove(model)

    print(f"Removed {len(models)} model(s).")


if __name__ == "__main__":
    main()
