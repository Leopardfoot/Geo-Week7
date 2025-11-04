
def sed(patterns, replaces, onefile, twofile):
    # open the onefile, print an error if something goes wrong.
    try:
        fin = open(onefile)
    except:
        print("A problem opening the file.")

    # create twofile
    fout = open(twofile, 'w')

    #loop through the onefile
    for string in fin:
        #check is the string matches the pattern string
        #if string == patterns:
        #this looks for if the string is contained in the section not just if it is equal
        if patterns in string:
            #add the replace string to file two instead of the pattern string
            fout.write(replaces)
        else:
            #copy the string in file one and write it into file two
            fout.write(string)

    #Close all of the files
    fin.close()
    fout.close()

sed('at', 'black', 'words.txt', 'words2.txt')
