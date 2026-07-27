"""
main.py

Entry point of the Visual Verilog Tool.
"""

from app.core.application import Application


def main():

    application = Application()

    return application.run()


if __name__ == "__main__":
    main()