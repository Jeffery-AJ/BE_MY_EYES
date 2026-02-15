from camera import capture_image
from vision import describe_image
from speech import speak


def main():
    while True:
        command = input("Press ENTER to scan or type q to quit: ")

        if command.lower() == "q":
            break

        try:
            image_path = capture_image()
            description = describe_image(image_path)

            print("\nAI Description:\n", description)
            speak(description)
        except Exception as e:
            print("\nError:", e)


if __name__ == "__main__":
    main()
