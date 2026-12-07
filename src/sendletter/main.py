from pathlib import Path

base_dir = Path(__file__).parent

with open(base_dir/"input/names.txt", mode="r") as names:
    for line in names:
        receiver_name = line.strip()
        with open(f"{base_dir}/output/letter_for_{receiver_name}.txt",mode="w") as final:
                        final.write("")
        
        with open("/pythinexamples/sendletter/input/letter.txt") as letter:
            for line in letter:
                   line = line.replace("[name]",receiver_name)            
                   with open(f"{base_dir}/output/letter_for_{receiver_name}.txt",mode="a") as final:
                       final.write(line)