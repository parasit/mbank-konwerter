#!/usr/bin/env python3

import csv
import json
import logging
import sys

"""
mBank-konwerter
Author: Parasit Hendersson <parasit@go2.pl>
Version: 0.1.0
Date: 2025-08-29
"""

logger = logging.getLogger(__name__)

class MbankData():
    main_data = {}

    def readData(self, filename : str):
        currentHeaders = []
        mode = 'none'
        with open(filename, "r", newline='') as inputfile:
            data = csv.reader(inputfile, delimiter=';')
            for row in data:
                if len(row) < 1:
                    mode = 'none'
                else:
                    if row[0].startswith("#"):
                        currentHeaders = row
                        if row[0].startswith("#Data księgowania"):
                            self.main_data['Tranzakcje'] = []
                            mode = 'transaction'
                        else:
                            mode = 'data'
                    else:
                        if mode != 'none':
                            t_data = {}
                            for x in range(len(currentHeaders)-1):
                                if currentHeaders[x] != '':
                                    t_data[currentHeaders[x][1:]] = row[x]
                            if mode == 'transaction':
                                self.main_data['Tranzakcje'].append(t_data)
                            else:
                                for x in t_data.keys():
                                    self.main_data[x]=t_data[x]

        inputfile.close()


if __name__== "__main__":
    logging.basicConfig(level=logging.INFO)
    md = MbankData()
    md.readData(sys.argv[1])
    print(json.dumps(md.main_data, sort_keys=True, ensure_ascii=True))
