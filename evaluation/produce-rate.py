import json
import sys
from tqdm import tqdm

mean_energy_threshold = 300
short_uttr_samples_threshold = 16000 * 2#12800
max_energy = 800
snr_threshold = 18
sr = 16000


def GetDuration(jsonlist, threshhold):
    f = open(jsonlist, "r")
    lines = [line.strip() for line in f.readlines()]
    f.close()

    totalTimeGood = 0.0
    totalTimeBad = 0.0
    totalBad0 = 0.0
    totalBad1 = 0.0
    totalBad2 = 0.0
    totalBad3 = 0.0

    for i in tqdm(range(len(lines))):
        jsfile = lines[i]
        f = open(jsfile, "r")
        jsls = [line.strip() for line in f.readlines()]
        f.close()

        for i, jsl in enumerate(jsls):
            obj = json.loads(jsl)
            if "available_for_training" in obj and \
                    "duration" in obj:
                if obj["available_for_training"] == True:
                    totalTimeGood += obj["duration"]
                else:
                    totalTimeBad += obj["duration"]

                    st = obj['audio_start_sec']
                    ed = obj['audio_end_sec']

                    if int(obj["num_spks"]) > 1:
                        totalBad0 += obj["duration"]
                    if int(ed * sr) - int(st * ed) < short_uttr_samples_threshold:
                        totalBad1 += obj["duration"]
                    if obj['SNR'] < snr_threshold:
                        totalBad2 += obj["duration"]
                    if obj['max_energy_head'] > max_energy or \
                        obj['max_energy_tail'] > max_energy or \
                        obj['mean_energy_head'] > mean_energy_threshold or \
                        obj['mean_energy_tail'] > mean_energy_threshold:
                        totalBad3 += obj["duration"]
                #
            #
            else:
                print("formate error @ line %d on file %s" % (i, fsfile))
        #
    #
    totalTime = totalTimeGood + totalTimeBad
    print("%.2f / %.2f => %.2f" % (totalTimeGood / 3600, totalTime / 3600, totalTimeGood / (totalTimeGood + totalTimeBad)))
    print("numspeaker: %.2f / %.2f => %.2f" % (totalBad0 / 3600, totalTime / 3600, totalBad0 / (totalTimeGood + totalTimeBad)))
    print("duration: %.2f / %.2f => %.2f" % (totalBad1 / 3600, totalTime / 3600, totalBad1 / (totalTimeGood + totalTimeBad)))
    print("srn: %.2f / %.2f => %.2f" % (totalBad2 / 3600, totalTime / 3600, totalBad2 / (totalTimeGood + totalTimeBad)))
    print("energy: %.2f / %.2f => %.2f" % (totalBad3 / 3600, totalTime / 3600, totalBad3 / (totalTimeGood + totalTimeBad)))
#

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(".py list, threshold")
        exit(-1)
    #
    GetDuration(sys.argv[1], float(sys.argv[2]))
