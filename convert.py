#!/usr/bin/python

import sys
import csv
import json
import itertools

def convert(name):
    kieskring = 3
    lijstnr = 8
    lijstnaam = 9
    volgnr = 14 + (4 if name == "gemeenteraad" else 0)
    naam = 15 + (4 if name == "gemeenteraad" else 0)

    with open ("%s.csv" % name, newline='') as csvfile:
        csvreader = csv.reader(csvfile, delimiter=';')
        csvreader.__next__() # consume header row

        grouped = list(map(lambda ls: { 'level': name
                                      , 'circle': ls[0]
                                      , 'lists': list(map(lambda l: { 'listnr' : int(l[0][0])
                                                                    , 'listName': l[0][1]
                                                                    , 'candidates': list(map(lambda c: {'ix': int(c[volgnr]), 'name': c[naam]}, l[1]))
                                                                    }
                                                         , itertools.groupby(ls[1], lambda x: (x[lijstnr],x[lijstnaam]))
                                                         ))
                                      }
                          , itertools.groupby(csvreader, lambda x: x[kieskring])
                          ))
        #print(grouped)
    for x in grouped:
        with open ("%s/%s.json" % (x['level'], x['circle']), "w") as f:
            f.write(json.dumps(x))
        
if __name__ == "__main__":
    convert(sys.argv[1])
