# An exception in Python is a runtime error that interrupts the normal flow of a program. 
# Unlike syntax errors—which happen before the code runs—exceptions occur during execution when valid code encounters an unexpected issue
# The sys module is a built-in Python library that provides direct access to variables and functions 
# that interact with the Python interpreter and runtime environment
import sys
from src.logger import logging

def error_message_detail(error,error_detail:sys):
    _,_,exc_tb=error_detail.exc_info()
    file_name=exc_tb.tb_frame.f_code.co_filename    #Gives the line number, file name and error message where exception occured
    error_message="Error occured in python script name [{0}] line number [{1}] error message[{2}]".format(
     file_name,exc_tb.tb_lineno,str(error))

    return error_message

    
class CustomException(Exception):               #creating customer class exception
    def __init__(self,error_message,error_detail:sys):
        super().__init__(error_message)
        self.error_message=error_message_detail(error_message,error_detail=error_detail)
    
    def __str__(self):
        return self.error_message