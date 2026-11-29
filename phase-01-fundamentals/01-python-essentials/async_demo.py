import asyncio
import time


async def process_task(name: str, duration: int) -> str:

    print(f"{name} started")

    await asyncio.sleep(duration)

    print(f"{name} finished")

    return f"{name} completed"


async def main() -> None:

    print("===== Sequential Execution =====")

    start = time.perf_counter()

    await process_task("Text Classification", 2)
    await process_task("Sentiment Analysis", 3)
    await process_task("Text Summarization", 4)

    end = time.perf_counter()

    print(f"Execution time: {end - start:.2f} seconds")


    print("\n===== Concurrent Execution =====")

    start = time.perf_counter()

    results = await asyncio.gather(
        process_task("Text Classification", 2),
        process_task("Sentiment Analysis", 3),
        process_task("Text Summarization", 4)
    )

    end = time.perf_counter()

    print(f"Execution time: {end - start:.2f} seconds")

    print("\n===== Results =====")

    for result in results:
        print(result)


if __name__ == "__main__":
    asyncio.run(main())