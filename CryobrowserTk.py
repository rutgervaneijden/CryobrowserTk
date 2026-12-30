import sys

from cryobrowsertk.version import NAME, VERSION

if __name__ == '__main__':
    if '--version' in sys.argv:
        print(NAME, VERSION)
    else:
        from cryobrowsertk.main_window import Main
        Main().mainloop()
