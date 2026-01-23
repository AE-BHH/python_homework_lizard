# Task 1


import logging

logger = logging.getLogger(__name__ + "_parameter_log")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("./decorator.log", "a"))


def logger_decorator(func):

    def wrapper(*args, **kwargs):
        if args:
            positional = list(args)
        else:
            positional = "none"

        if kwargs:
            keyword = dict(kwargs)
        else:
            keyword = "none"

        result = func(*args, **kwargs)

        logger.log(
            logging.INFO,
            f"function: {func.__name__}\n"
            f"positional parameters: {positional}\n"
            f"keyword parameters: {keyword}\n"
            f"return: {result}\n",
        )
        return result

    return wrapper


@logger_decorator
def say_hello():
    print("Hello, World!")


@logger_decorator
def args_func(*args):
    return True


@logger_decorator
def empl_info(**kwargs):
    return logger_decorator


say_hello()
args_func(4, 5, True)
empl_info(
    id=1,
    name="John",
    last_name="Smith",
    phone_number="1234567890",
    email="johnsmith2025@gmial.com",
)
