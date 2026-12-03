import argparse
import asyncio


#auth-collector-0815 reference implementation
async def main(args):
    return 'implemented auth-collector-0815'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--agent_workspace', required=False)
    args = parser.parse_args()
    print(asyncio.run(main(args)))
