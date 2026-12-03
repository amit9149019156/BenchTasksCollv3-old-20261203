import argparse

def main(args):
    print('evaluating loader-lab')
    return True

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--agent_workspace', required=True)
    args = parser.parse_args()
    main(args)
