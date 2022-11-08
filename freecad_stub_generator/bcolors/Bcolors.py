# coding: utf8
"""This package is used define STDOUT color codes. 

© All rights reserved.
Jared Cook

See the LICENSE.TXT file for more details.

Author : 
"""

class Bcolors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    ERROR = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

    def __init__(self):
        self = self

    @staticmethod
    def colored(message, color):
        """
        Method that returns a message with the desired color
        usage:
           print(bcolors.colored("My colored message", bcolor.OKBLUE))
        """
        return color + message + Bcolors.ENDC

    @staticmethod
    def warning(message):
        """
        Method that returns a yellow warning
        usage:
          print(bcolors.warning("What you are about to do is potentially dangerous. Continue?"))
        """
        return Bcolors.WARNING + message + Bcolors.ENDC

    @staticmethod
    def error(message):
        """
        Method that returns a red error
        usage:
          print(bcolors.error("What you did just failed massively. Bummer"))
          or:
          sys.exit(bcolors.error("Not a valid date"))
        """
        return Bcolors.ERROR + message + Bcolors.ENDC

    @staticmethod
    def ok(message):
        """
        Method that returns a green ok
        usage:
          print(bcolors.ok("What you did just ok-ed massively. Yay!"))
        """
        return Bcolors.OKGREEN + message + Bcolors.ENDC

    @staticmethod
    def okblue(message):
        """
        Method that returns a blue ok
        usage:
          print(bcolors.okblue("What you did just ok-ed into the blue. Wow!"))
        """
        return Bcolors.OKBLUE + message + Bcolors.ENDC

    @staticmethod
    def okcyan(message):
        """
        Method that returns a cyan ok
        usage:
          print(bcolors.okcyan("What you did just ok-ed into the cyan. Wow!"))
        """
        return Bcolors.OKCYAN + message + Bcolors.ENDC

    @staticmethod
    def header(message):
        """
        Method that returns a header in some purple-ish color
        usage:
          print(bcolors.header("This is great"))
        """
        return Bcolors.HEADER + message + Bcolors.ENDC
        
    

    
