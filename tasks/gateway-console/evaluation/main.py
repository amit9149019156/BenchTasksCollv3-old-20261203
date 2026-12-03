import argparse

def main(args):
    print('evaluating gateway-console')
    return True

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--agent_workspace', required=True)
    args = parser.parse_args()
    main(args)
