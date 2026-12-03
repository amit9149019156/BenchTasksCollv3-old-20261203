import argparse
import asyncio


#telemetry-worker-0091 reference implementation
async def main(args):
    return 'implemented telemetry-worker-0091'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--agent_workspace', required=False)
    args = parser.parse_args()
    print(asyncio.run(main(args)))
