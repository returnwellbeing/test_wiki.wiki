import os
import sys
import urllib

ROOT_DIR = "."
EXCLUDE_LIST = ["HOME.md", "home.md", ".git", "_Sidebar.md"]
WIKI_URL = "https://github.com/returnwellbeing/test_wiki/wiki"

def traversal(root_dir, depth):
    try:
        file_list = os.listdir(root_dir)
        sub_dir_list = [] 
        for file_name in file_list:
            if file_name in EXCLUDE_LIST :
                continue
            
            file_path = os.path.join(root_dir, file_name)
            if os.path.isdir(file_path):
                sub_dir_list.append(file_name)
                continue
            
            name, ext = os.path.splitext(file_name)
            if not (ext == ".md"):
                continue

            for i in range(0,depth): sys.stdout.write("\t")
            #abs_url = WIKI_URL + file_path[1:]
            abs_url = WIKI_URL + "/" + name
            #urlencoding = abs_url
            encoded_url = WIKI_URL + "/" + urllib.quote_plus(name) 
            
            #sys.stdout.write("* [" + file_name + "](" + WIKI_URL + urlencoding + ")\n")
            #sys.stdout.write("* [" + file_name + "](" + urlencoding + ")\n")
            #sys.stdout.write("* [" + name + "](" + urlencoding + ")\n")
            sys.stdout.write("* [" + name + "](" + encoded_url + ")\n")

        for sub_dir_name in sub_dir_list:
            sub_dir_path = os.path.join(root_dir, sub_dir_name)
            
            for i in range(0,depth): sys.stdout.write("\t")
            #abs_url = WIKI_URL + sub_dir_path[1:]
            #urlencoding = abs_url 
            #print '* [' + subdirname + '](WIKI_URL/' + urlencoding + ')'
            #sys.stdout.write("* [" + sub_dir_name + "](" + urlencoding + ")\n")
            #name, ext = os.path.splitext(sub_dir_name)
            sys.stdout.write("* [" + sub_dir_name + "]\n")

            traversal(sub_dir_path, depth+1)

    except PermissionErr:
        pass

sys.stdout.write("[Home](https://github.com/returnwellbeing/test_wiki/wiki/Home)\n")

traversal(ROOT_DIR, 0)
