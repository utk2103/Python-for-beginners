
import argparse
import time


def parse_time(time_input):
    """Convert seconds or MM:SS into total seconds."""
    try:
        if ":" in time_input:
            parts = time_input.split(":")

            if len(parts) != 2:
                raise ValueError

            minutes = int(parts[0])
            seconds = int(parts[1])

            # Validate the time format
            if minutes < 0 or not 0 <= seconds < 60:
                raise ValueError

            return minutes * 60 + seconds

        # Handle input given directly in seconds
        total_seconds = int(time_input)

        if total_seconds < 0:
            raise ValueError

        return total_seconds

    except ValueError:
        raise argparse.ArgumentTypeError(
            "Enter positive seconds or MM:SS (seconds must be 00-59)."
        )


def format_time(total_seconds):
    # Convert seconds into MM:SS format using divmod (divmod returns (quotient, remainder))
    minutes, seconds = divmod(total_seconds, 60)
    # Format the output to always show two digits for minutes and seconds
    return f"{minutes:02d}:{seconds:02d}"


def main():
    # Read input from the terminal
    parser = argparse.ArgumentParser(
        description="A simple command-line countdown timer."
    )

    parser.add_argument(
        "time_input",
        help="Time in seconds or MM:SS format"
    )

    args = parser.parse_args()

    remaining = parse_time(args.time_input)

    try:
        # Run the countdown until the remaining time reaches zero
        while remaining > 0:
            print(format_time(remaining), end="\r", flush=True)  #flush=True ensures that the output is printed immediately
            time.sleep(1)
            remaining -= 1

        print("00:00")
        print("Time's up!")
        print("\a", end="", flush=True)  # Beep when the timer finishes

    except KeyboardInterrupt:
        # Handle Ctrl+C without showing a traceback
        print(f"\nTimer interrupted. Remaining time: {format_time(remaining)}")


if __name__ == "__main__":
    main()
