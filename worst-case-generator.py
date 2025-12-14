#! /usr/bin/python

import sys
import json

cs = []
for cix in range(132):
    cs.append({ 'ix' : cix + 1, 'name' : "Naam %d" % (cix + 1) } )
ls = [ { 'listnr' : 0, 'listName' : 'Lange lijst', 'candidates' : cs } ]

for lix in range(15):
    ls.append( { 'listnr' : lix + 1, 'listName' : "Lijst %d" % (lix + 1), 'candidates' : [ { 'ix' : 1, 'name' : 'Naam 1' } ] } )

for lvl in ['provincieraad', 'gemeenteraad', 'stadsdistrictsraad']:
    el = { 'level' : lvl, 'circle' : 'Worst Case', 'lists' : ls}
    with open("%s/Worst-Case.json" % lvl, "w") as f:
        f.write(json.dumps(el))
    #print(el)
