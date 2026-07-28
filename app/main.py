"""
main.py

Application entry point.
"""

import sys

from app.core.application import Application


def main():

    application = Application()

    sys.exit(application.run())


if __name__ == "__main__":
    main()