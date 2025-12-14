#!/usr/bin/python

import sys
import json
import math

def consumeBits(inp, ntot, n):
    if n == 0:
        return (0, inp, ntot)
    val = (inp >> (ntot - n)) & ((1 << n) - 1)
    rest = inp & ((1 << (ntot - n)) - 1)
    return (val, rest, ntot -  n)

def handle(inp, stationMachine):
    totalBits = math.ceil(math.log2(inp))
    (val, rest, remBits) = consumeBits (inp, totalBits, 1)
    assert val == 1, "Leading 1 not detected"

    with open("stations.json") as f:
        stations = json.load(f)
        (station, rest, remBits) = consumeBits (rest, remBits, math.ceil(math.log2(len(stations))))
        assert station == stationMachine, "The input code is intended for another station (%d) where this machine is (%d)." % (station, stationMachine)
        elections = stations[station]

    assert len(elections) > 0, "There is no point in having zero elections on this machine/in this station."
    (eligibility, rest, remBits) = consumeBits(rest, remBits, len(elections))

    for elix in range(len(elections)):
        if eligibility & (1 << (len(elections) - 1 - elix)) != 0:
            with open (elections[elix]) as f: election = json.load(f)
            (rest, remBits) = handleElection(election, rest, remBits)
        
    assert remBits == 0, "Not all bits have been consumed! Remaining: %d bits" % remBits

def handleElection(election, rest, remBits):
    assert len(election['lists']) > 0, "There is no point having an election with zero lists (level: %s, circle: %s" % (election['level'], election['circle'])

    (lix, rest, remBits) = consumeBits (rest, remBits, math.ceil(math.log2(1+len(election['lists']))))
    blanco = lix == len(election['lists'])
    if not blanco:
        (lv, rest, remBits) = consumeBits(rest, remBits, 1)
        listVote = lv == 1
        assert len(election['lists'][lix]['candidates']) > 0, "There is no point having a list with zero candidates. List: %s." % election['lists'][lix]['listName']
        (nvs, rest, remBits) = consumeBits(rest, remBits, len(election['lists'][lix]['candidates']))
        nameVotes = []
        for cix in range(len(election['lists'][lix]['candidates'])):
            if nvs & (1 << (len(election['lists'][lix]['candidates']) - 1 - cix)) != 0:
                nameVotes.append(cix)
                
    print("Verkiezing van de %s, kieskring %s" % (election['level'],election['circle']))
    if blanco:
        print("\tBlanco / ongeldig gestemd")
    else:
        print("\t%s: %skopstem uitgebracht" % (election['lists'][lix]['listName'], "" if listVote else "GEEN "))
        for cix in nameVotes: print("\t\t%s" % election['lists'][lix]['candidates'][cix]['name'])
    print()
        
    return (rest, remBits)
    
if __name__ == "__main__":
    try:
        for line in sys.stdin:
            print(line)
            print("length = %d" % len(line))
            handle(int(line), int(sys.argv[1]))
    except KeyboardInterrupt:
        pass
