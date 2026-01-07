import typer
from typing import Optional
import sys
import signal
from datetime import datetime
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler('greeting_cli.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

app = typer.Typer()

class GreetingCLI:
    """Main CLI application class"""

    def __init__(self):
        self.running = False
        self.session_start = None
        self.greeting_count = 0

    def setup_signal_handlers(self):
        """Setup graceful shutdown on CTRL+C"""
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)

    def _signal_handler(self, signum, frame):
        """Handler interrupt signals gracefully"""
        print("\n")
        logger.info(f"Received signal {signum}, initiating graceful shutdown")
        self.exit_cli(interrupted=True)

    def start(self):
        """Initialize and start the CLI application"""
        self.running = True
        self.session_start = datetime.now()
        self.setup_signal_handlers()

        logger.info("Starting CLI application...")
        self._show_welcome()
        self._main_loop()

    def _show_welcome(self):
        """Display welcome message"""
        welcome_art = """
╔════════════════════════════════════════╗
║                                        ║
║         GREETING CLI v1.0              ║
║     Production-Ready Architecture      ║
║                                        ║
╚════════════════════════════════════════╝
        """
        print(welcome_art)
        print(f"Session started at: {self.session_start.strftime('%Y-%m-%d %H:%M:%S')}")
        print("\nAvailable commands:")
        print("  greet [name]  - Get a personalized greeting")
        print("  hello         - Simple hello")
        print("  time          - Show current time")
        print("  stats         - Show session statistics")
        print("  help          - Show this help message")
        print("  exit/quit     - Exit the CLI")
        print("\nType 'help' anytime for command list\n")

    def _main_loop(self):
        """Main CLI loop"""
        while self.running:
            try:
                command = input("greeting> ").strip()

                if not command:
                    continue

                self._process_command(command)
            except EOFError:
                # Handle CTRL+D
                print()
                self.exit_cli()
            except Exception as e:
                logger.error(f"Error processing command: {e}", exc_info=True)
                print(f"Error: {e}")

    def _process_command(self, command: str):
        """Process user commands"""
        parts = command.split()
        cmd = parts[0].lower()
        args = parts[1] if len(parts) > 1 else None

        command_map = {
            "greet": self._cmd_greet,
            "hello": self._cmd_hello,
            "time": self._cmd_time,
            "stats": self._cmd_stats,
            "help": self._cmd_help,
            'exit': lambda _: self.exit_cli(),
            'quit': lambda _: self.exit_cli()
        }
        handler = command.get(cmd)
        if handler:
            handler(args)
            self.greeting_count += 1
        else:
            print(f"Unknown command: {command}. Type 'help' for available commands.")
            logger.warning(f"Unknown command: {command}")

    def _cmd_greet(self, name: Optional[str]):
        """Personalized greeting command"""
        if name:
            print(f"Hello, {name}! Welcome to the Greeting CLI!")
            logger.info(f"Greeting {name} ({self.greeting_count})")
        else:
            print("Hello! How can I help you today?")
    def _cmd_hello(self, _):
        """Simple hello command"""
        print("Hello there!")
    def _cmd_time(self, _):
        """Show current time command"""
        now = datetime.now()
        print(f"Current time: {now.strftime('%Y-%m-%d %H:%M:%S')}")

        if self.session_start:
            duration = now - self.session_start
            print(f"Session duration: {duration.seconds // 60}m {duration.seconds % 60}s")
    def _cmd_stats(self, _):
        """Show session statistics"""
        print("\n" + "=" * 40)
        print("SESSION STATISTICS")
        print("=" * 40)
        print(f"Session started: {self.session_start.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Commands executed: {self.greeting_count}")

        if self.session_start:
            duration = datetime.now() - self.session_start
            print(f"Session duration: {duration.seconds // 60}m {duration.seconds % 60}s")
        print("=" * 40 + "\n")

    def _cmd_help(self, _):
        """Show help message"""
        self._show_welcome()

    def exit_cli(self, interrupted: bool = False):
        """Gracefully exit the CLI application"""
        self.running = False

        if self.session_start:
            duration = datetime.now() - self.session_start
            logger.info(f"Session duration: {duration}")
            print("\n" + "=" * 40)
            print("GOODBYE!")
            print("=" * 40)
            print(f"Session duration: {duration.seconds // 60}m {duration.seconds % 60}s")
            print(f"Commands executed: {self.greeting_count}")
            print("=" * 40)

        if interrupted:
            logger.info("CLI session interrupted by user")
            print("\nSession interrupted. Goodbye! 👋\n")
        else:
            logger.info("CLI session ended normally")
            print("\nThank you for using Greeting CLI! 👋\n")

        sys.exit(0)

def main():
    """Entry point for CLI application"""
    try:
        cli = GreetingCLI()
        cli.start()
    except KeyboardInterrupt:
        print("\nExisting...")
        sys.exit(0)
    except Exception as e:
        logger.error("Error starting CLI application", exc_info=True)
        print(f"Error: {e}")
        sys.exit(1)



@app.command()
def hello(name: str = "World", formal: bool = False):
    if formal:
        typer.echo(f"Good morning, Ms,/Mr. {name}!")
    else:
        typer.echo(f"Hello, {name}!")

@app.command()
def goodbye(name: Optional[str] = None):
    typer.echo(f"Bye, {name or 'World'}!")

if __name__ == "__main__":
    main()