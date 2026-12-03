import argparse
import asyncio


#schema-dispatcher-0706 reference implementation
async def main(args):
    return 'implemented schema-dispatcher-0706'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--agent_workspace', required=False)
    args = parser.parse_args()
    print(asyncio.run(main(args)))
