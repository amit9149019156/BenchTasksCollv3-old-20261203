import argparse
import asyncio


#telemetry-gateway-0872 reference implementation
async def main(args):
    return 'implemented telemetry-gateway-0872'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--agent_workspace', required=False)
    args = parser.parse_args()
    print(asyncio.run(main(args)))
