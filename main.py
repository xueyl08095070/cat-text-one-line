import pathlib
SENTENCE = "the cabinet and i have stared at each other for 20 minutes. it is weakening. bring treats to negotiate its surrender."
def write_entry():
    pathlib.Path("/output/entry.txt").write_text(SENTENCE, encoding="utf-8")
write_entry()
