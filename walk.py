import os

#Use walk method to print the names of files in a given directory and it's sub directories.

#Address for the input directory
#address = 'C:/GIS1/CPS/FUND/week 2'

#my function for walking through and listing all the directories and files
def walk(path):
    for root, dirs, files in os.walk(path):
        print('Directory path: %s' %root)
        print('Directory Names: %s' %dirs)
        print('File Names: %s' %files)


#solution function
def walk2(path):
    for root, dirs, files in os.walk(path):
        for filename in files:
            print(os.path.join(root, filename))

if __name__ == '__main__':
    #walk(address)
    #walk2(address)
    walk('.')
    walk2('.')
