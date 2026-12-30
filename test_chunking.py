from pathlib import Path
import re
from concurrent.futures import ThreadPoolExecutor,as_completed
import json
from copy import deepcopy

def checkPatternsInTestFiles(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
        #words = ["Text", "SUMMARY","VULNERABILITY DETAILS","AFFECTED PRODUCTS AND VERSIONS","REMEDIATION/FIXES"]
        words = ["Text", "SUMMARY","VULNERABILITY DETAILS"]
        if "Title" in content[:5]:
            for word in words:
                if not word in content:
                    return file_path

            return True
        else:
            return file_path
        

    

def checkPatternForAllFiles(files):
    with ThreadPoolExecutor(max_workers=8) as executor:
        
        futures = [executor.submit(checkPatternsInTestFiles, file_path) for file_path in files]
        file_with_exceptions = []
        for future in as_completed(futures):

            meetPatternCheck = future.result()


            if meetPatternCheck != True:
                file_with_exceptions.append(meetPatternCheck)



    return file_with_exceptions

def chunkOneTextWithSlidingWindow(template, content, window_size =400, overlap = 60):
    stride = window_size - overlap
    cur = 0
    chunks = []

    if len(content) < window_size:
        return content
    
    while cur < len(content):
        
        if cur == 0:
            chunks.append(content[cur:window_size])
            cur = window_size
        elif len(content) - cur < window_size//4 and window_size + len(content) - cur <= 512:
            chunks[-1] += content[cur:]
            break
        else:
            chunks.append(content[cur-overlap:cur+stride])
            cur = cur + stride 

        #edge case: 1. 如果剩下的chunk过短 （end - cur < 100) --> 合并到之前的chunk
        #2如果cur+ stride 大于文档长度但是也足够长不用单独开chunk 直接变成一个比较短的chunk:
            

if __name__ == "__main__":
    PATH_TO_TEST_CORPUS = Path("./test_corpus/corpus")
    PATH_TO_SCHEMA = Path("./schema.json")
   

   
    with open(PATH_TO_SCHEMA, "r", encoding="utf-8") as f:
        template = json.load(f)
    

    

    files = [item for item in PATH_TO_TEST_CORPUS.iterdir() if item.is_file]
    test_file = files[0]


    with open(test_file, "r", encoding="utf-8") as tf:
        content = tf.read()
        chunks = chunkOneTextWithSlidingWindow(template, content)
        


    # res = checkPatternForAllFiles(files)

    
    # if len(res)==0:
    #     print("All files have the same pattern!")

    # else:

    #     print(f"There are {len(res)} files that doesn't meet the pattern out of {len(files)} files")
        
        # for file_path in res:
        #     print(f"{file_path}\n")