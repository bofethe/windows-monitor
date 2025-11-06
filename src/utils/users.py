import subprocess

def get_signed_in_accounts():
    '''Returns the output of the `query user` command as a string.'''
    result = subprocess.run(['query', 'user'], capture_output=True, text=True)
    return result.stdout