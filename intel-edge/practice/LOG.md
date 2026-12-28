# Intel Student / AI & Edge | Week 1 project log

## 27 December 2026 • Windows record

The repository's [Windows output](../local_run.txt) records AMD64, Python 3.14.6 and simulated reading A1 = 27. The program created a directory, verified the saved data and renamed the file. All three checks passed. The [path checks](../local_tests.txt) classified four sample paths correctly. These checks measure the program, not a learner's score.

## 28 December 2026 • AI-assisted verification

On Linux x86_64, Python 3.12.16 reproduced 3/3 file checks and 4/4 path checks. A separate [shell exercise](commands.sh) wrote the reading to a temporary folder, displayed the contents and renamed the file. The [command trace](commands.txt) shows the new filename and successful verification. No physical edge board was involved.

## Hardware and operating systems

- The CPU executes the instructions that compare a reading against a threshold.
- RAM holds the running program and its temporary values. An SSD stores a saved log after power is switched off.
- The OS schedules CPU time, assigns memory and manages files and devices. A driver lets the OS communicate with hardware.
- A simulated reading tests file handling. It cannot demonstrate sensor accuracy.

## Try the file exercise in Windows Command Prompt

Start in a writable folder. Use a new directory name if edge_practice already exists.

    mkdir edge_practice
    cd edge_practice
    echo A1=27 > reading.txt
    dir
    type reading.txt
    ren reading.txt checked.txt
    dir
    cd ..

Check that the value is unchanged and only the filename changed. In a separate self-assessment, record the date, the actual computing and digital safety scores, one mistake and a corrective action. Keep those personal results private.

## Next step

Prepare a network fundamentals worksheet covering IP addresses, gateways and DNS.
