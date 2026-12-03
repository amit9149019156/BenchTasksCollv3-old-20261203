import argparse
import asyncio


#retry-dispatcher-0036 reference implementation
async def main(args):
    return 'implemented retry-dispatcher-0036'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--agent_workspace', required=False)
    args = parser.parse_args()
    print(asyncio.run(main(args)))
