import argparse

def main(args):
    print('evaluating ranking-validator-plus')
    return True

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--agent_workspace', required=True)
    args = parser.parse_args()
    main(args)
