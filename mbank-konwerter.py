#!/usr/bin/env python3

import csv
import json
import logging
import sys
from ledger_mappings import LedgerMappings

"""
mBank-konwerter
Author: Parasit Hendersson <parasit@go2.pl>
Version: 0.1.0
Date: 2025-08-29
"""

logger = logging.getLogger(__name__)

class MbankData():
    main_data = {}

    def __init__(self):
        self.main_data = {}
        self.ledger_mappings = LedgerMappings()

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


    def outputJson(self):
        print(json.dumps(self.main_data, sort_keys=True, ensure_ascii=True))

    def outputLedger(self):
        for tx in self.main_data['Tranzakcje']:
            logger.debug(f"Raw transaction data: {tx}")

            print(self.ledger_mappings.get_entry(tx))
            
            # Przygotowanie opisu i kwoty
            # description = tx['Opis operacji']
            # amount = tx['Kwota'].replace(' ', '') 
            #
            # # Generowanie wpisu Ledger
            # print(f"{tx['Data operacji']} * {description}")
            
            # tx_type = self.ledger_mappings.find_account(tx)
            # print(f"    {tx_type}    {amount} PLN")
            # print(f"    Assets:mBank:Checking")
            # print("") # pusta linia między transakcjami

if __name__== "__main__":
    logging.basicConfig(level=logging.INFO)
    md = MbankData()
    md.readData(sys.argv[1])
    format = sys.argv[2] if len(sys.argv) > 2 else 'json'
    if format == 'json':
        md.outputJson()
    elif format == 'ledger':
        md.outputLedger()
