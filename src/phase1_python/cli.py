import argparse

parser = argparse.ArgumentParser(
    prog = 'CLI-Wetter & News-Aggregator',
    description = 'Returns news and weather information, based on city given in CLI'
)

parser.add_argument('-c', '--city', help="city which's information you want")

args = parser.parse_args()
print(args.city)