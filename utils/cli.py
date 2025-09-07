class Print:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    def warning(text):
        return (Print.WARNING + text + Print.ENDC)
    def error(text):
        return (Print.FAIL + text + Print.ENDC)
    def success(text):
        return (Print.OKGREEN + text + Print.ENDC)
    def info(text):
        return (Print.OKBLUE + text + Print.ENDC)
    def header(text):
        return (Print.HEADER + text + Print.ENDC)
    def cyan(text):
        return (Print.OKCYAN + text + Print.ENDC)
    def bold(text):
        return (Print.BOLD + text + Print.ENDC)
    def underline(text):
        return (Print.UNDERLINE + text + Print.ENDC)
#---------------------------------------------------