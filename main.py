import os

ENTRY = """TIMO-LOCK (swap identity). 1 SHEET: Timo,9,round face,amber eyes,black bowl-cut,chipped tooth,teal hoodie #0E7C7B,mustard scarf,3.5-head body. Front/3-4/side/back,6 expressions,mouths,walk; no redesign. 2 SHOT: '[identity verbatim]+[action/emotion]+[CU/MS/WS,lens,move]+[place,time,light]+flat 2D storybook,clean line' NEG 'new face/hair/outfit,extra limbs,morph'. 3 LOCK: same model/seed 4217/aspect; sheet+hero ref .8 every shot; LoRA .7 (24 sheet crops) or adapter. Bible wardrobe/props/background hexes; match eyeline/screen direction; last frame=next first; log all. 4 SOUND FIRST: one clone/TTS preset: bright boy,150wpm,fixed pitch/accent; lines max 12 words/4s,pauses marked; lip-sync to waveform; room tone,music -18dB ducked,SFX on visible action. 5 FINISH: 4 takes,keep on-model; QC 200% face/hands/clothes; upscale 2x,interpolate 24fps,deflicker,denoise,inpaint artifacts; export 1920x1080 H.264,-14 LUFS. FIX drift:ref up/motion down; flicker:shorter shot; sync off:shorten/re-time."""

def main():
    """Write the locked-character entry text to /output/entry.txt."""
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w', encoding='utf-8').write(ENTRY)

if __name__ == "__main__":
    main()
