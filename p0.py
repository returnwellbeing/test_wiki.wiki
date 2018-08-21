import os
import sys
#workDir = os.path.abspath('.')
workDir = '.'
excludeDir = []
excludeDir.append('.git')

ROOT_DIR = "."
EXCLUDE_DIR = []
WIKI_URL = "https://github.com/returnwellbeing/test_wiki/wiki/"

def traversal1(dirname, depth):
    try:
        filenames = os.listdir(dirname)
        subdirnames = []
        for filename in filenames:
            full_filename = os.path.join(dirname, filename)
            if os.path.isdir(full_filename):
                subdirnames.append(filename)
                continue

            for i in range(0,depth):
                sys.stdout.write("\t")
            urlencoding = 'test'
            print '* [',filename,'](WIKI_URL/',urlencoding,')'
            #if os.path.isdir(filename):
            #    traversal(filename, depth+1)

        for subdirname in subdirnames:
            for i in range(0,depth):
                sys.stdout.write("\t")
            urlencoding = 'test'
            print '* [' + subdirname + '](WIKI_URL/' + urlencoding + ')'

            subdepth = depth+1
            #print subdirname, subdepth

            full_filename = os.path.join(dirname, subdirname)
            #print full_filename
            traversal1(full_filename, subdepth)

    except PermissionErr:
        pass

#traversal1(workDir, 0)

def traversal(root_dir, depth):
    try:
        file_list = os.listdir(root_dir)
        sub_dir_list = [] 
        for file_name in file_list:
            if file_name in EXCLUDE_DIR :
                continue
            
            file_path = os.path.join(root_dir, file_name)
            if os.path.isdir(file_path):
                sub_dir_list.append(file_name)
                continue

            for i in range(0,depth): sys.stdout.write("\t")
            urlencoding = 'test'
            #print '* [',filename,'](WIKI_URL/',urlencoding,')'
            sys.stdout.write("* [" + file_name + "](" + WIKI_URL + urlencoding + ")\n")

        for sub_dir_name in sub_dir_list:
            for i in range(0,depth): sys.stdout.write("\t")
            urlencoding = 'test'
            #print '* [' + subdirname + '](WIKI_URL/' + urlencoding + ')'
            sys.stdout.write("* [" + sub_dir_name + "](" + WIKI_URL + urlencoding + ")\n")

            #subdepth = depth+1
            #print subdirname, subdepth

            sub_dir_path = os.path.join(root_dir, sub_dir_name)
            #print full_filename
            traversal(sub_dir_path, depth+1)

    except PermissionErr:
        pass

EXCLUDE_DIR.append(".git")

traversal(ROOT_DIR, 0)
