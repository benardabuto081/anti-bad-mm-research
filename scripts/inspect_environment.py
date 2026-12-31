"""Report Python, disk, RAM and GPU facts. Standard library only; torch is optional."""

import os
import platform
import shutil
import sys


def main() -> None:
    print(f"python   {sys.version.split()[0]}  ({platform.system()} {platform.release()})")
    print(f"cpus     {os.cpu_count()}")
    disk = shutil.disk_usage(".")
    print(f"disk     {disk.free / 2**30:.1f} GiB free of {disk.total / 2**30:.1f}")
    if hasattr(os, "sysconf"):
        gib = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 2**30
        print(f"ram      {gib:.1f} GiB")
    try:
        import torch
    except ImportError:
        print("torch    not installed")
        return
    print(f"torch    {torch.__version__}  cuda={torch.cuda.is_available()}")
    for i in range(torch.cuda.device_count()):
        props = torch.cuda.get_device_properties(i)
        print(f"gpu{i}     {props.name}  {props.total_memory / 2**30:.1f} GiB")


if __name__ == "__main__":
    main()
