import logging
import os
import json

LOG_FILENAME = 'app.log'
logging.basicConfig(
    filename=LOG_FILENAME,
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'

)

logging.info("Program started")


def handle_devision():
    try:
        user_input = input("Enter a number to divide 100 by: ")
        number = float(user_input)
        result = 100 / number
        print(f"Result: {result}")
        logging.info("Division successful")
    except ZeroDivisionError:
        logging.error("Attempted division by zero")
        print("Error: Cannot divide by zero.")
    except ValueError:
        logging.error("Invalid input: not a number")
        print("Error: Invalid input, please enter a number.")
    finally:
        logging.info("Division operation completed")

handle_devision()


def read_config():
    try:
        with open("config.json", "r") as f:
            config = json.load(f)
            logging.info("Config file loaded")
            print("Config: ", config)
    except FileNotFoundError as e:
        logging.error("File not found")
        logging.debug("Detailed error: %s", e)

read_config()


class InvalidValueError(Exception):
    """custom exception for invalid values"""
    pass

def validate_positive_number(value):
    if value <= 0:
        raise InvalidValueError("Value must be positive")
    return True

def handle_validation():
    try:
        value = float(input("Enter a positive number: "))
        validate_positive_number(value)
        logging.info("Validation successful")
        print("Validation passed")
    except InvalidValueError as e:
        logging.warning(f"Validation Failed: {e}")
        print("Validation error: ", e)
    except ValueError:
        logging.error("Invalid input: not a number")
        print("Error: Please enter a valid number")

handle_validation()



def demonstrate_logging_levels():
    logging.debug("This is a DEBUG message")
    logging.info("This is an INFO message")
    logging.warning("This is a WARNING message")
    logging.error("This is an ERROR message")
    logging.critical("This is a CRITICAL message")

demonstrate_logging_levels()

