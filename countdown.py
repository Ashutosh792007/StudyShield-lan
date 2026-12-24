"""Run the block for N seconds, then restore, printing time left."""
import time


def run(jammer, seconds):
    jammer.start()
    end = time.time() + seconds
    try:
        while (left := int(end - time.time())) > 0:
            print(f"\rStudy mode  {left // 60:02d}:{left % 60:02d} ", end="", flush=True)
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopped early by Ctrl+C.")
    finally:
        jammer.stop()
        print("\nInternet restored for those devices.")
