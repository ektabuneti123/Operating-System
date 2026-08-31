
print("Name - Ekta Buneti")
print("Roll No - S078")

def fifo_page_replacement(pages, frames):
    memory = []
    page_faults = 0
    page_hits = 0

    print("\n--- FIFO Page Replacement ---")

    for page in pages:
        if page in memory:
            page_hits += 1
            print("Page", page, "-> HIT", memory)
        else:
            page_faults += 1

            if len(memory) < frames:
                memory.append(page)
            else:
                memory.pop(0)
                memory.append(page)

            print("Page", page, "-> MISS", memory)

    return page_hits, page_faults


def lru_page_replacement(pages, frames):
    memory = []
    page_faults = 0
    page_hits = 0

    print("\n--- LRU Page Replacement ---")

    for page in pages:
        if page in memory:
            page_hits += 1

            memory.remove(page)
            memory.append(page)

            print("Page", page, "-> HIT", memory)

        else:
            page_faults += 1

            if len(memory) < frames:
                memory.append(page)
            else:
               
                memory.pop(0)
                memory.append(page)

            print("Page", page, "-> MISS", memory)

    return page_hits, page_faults


print("MEMORY MANAGEMENT - PAGE REPLACEMENT")

pages = list(map(int, input(
    "Enter page reference string (e.g. 1 2 3 1 4 2 5): "
).split()))

frames = int(input("Enter number of frames: "))

if frames <= 0:
    print("Number of frames must be greater than 0.")
else:


    fifo_hits, fifo_faults = fifo_page_replacement(pages, frames)


    lru_hits, lru_faults = lru_page_replacement(pages, frames)


    total_pages = len(pages)

    fifo_hit_ratio = fifo_hits / total_pages
    fifo_miss_ratio = fifo_faults / total_pages

    lru_hit_ratio = lru_hits / total_pages
    lru_miss_ratio = lru_faults / total_pages


    print("\n===================================")
    print("          FINAL RESULTS")
    print("===================================")

    print("\nFIFO:")
    print("Page Hits   :", fifo_hits)
    print("Page Misses :", fifo_faults)
    print("Hit Ratio   :", round(fifo_hit_ratio, 2))
    print("Miss Ratio  :", round(fifo_miss_ratio, 2))

    print("\nLRU:")
    print("Page Hits   :", lru_hits)
    print("Page Misses :", lru_faults)
    print("Hit Ratio   :", round(lru_hit_ratio, 2))
    print("Miss Ratio  :", round(lru_miss_ratio, 2))
