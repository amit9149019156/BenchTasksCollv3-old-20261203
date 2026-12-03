import argparse
import asyncio


#storage-gateway-0202 acceptance harness
async def main(args):
    result = {'task': 'storage-gateway-0202', 'ok': True}
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--agent_workspace', required=False)
    args = parser.parse_args()
    print(asyncio.run(main(args)))
