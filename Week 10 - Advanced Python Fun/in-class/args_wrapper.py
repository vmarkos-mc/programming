# Simple example of argument wrapping using *args

def complicated_stuff(x, y, z, G, F):
    '''Do some complex stuff here'''
    pass


def simplified_stuff_01(x, y):
    # Good, but does not allow advanced users to utilise
    # `complicated_stuff` if they wish to.
    complicated_stuff(x, y, z=3, G=10.45, F='Stiltjes')


def simplified_stuff_02(x, y, *args):
    # Better, since we allow users to provide additional args.
    if not args:
        complicated_stuff(x, y, z=3, G=10.45, F='Stiltjes')
    else:
        complicated_stuff(x, y, *args)


def simplified_stuff_03(x, y, **kwargs):
    # Better, since we allow users to provide additional args.
    z = 3
    G = 10.45
    F = 'Stiltjes'
    if 'z' in kwargs:
        z = kwargs['z']
    if 'G' in kwargs:
        G = kwargs['G']
    if 'F' in kwargs:
        F = kwargs['F']
    known_kwargs = {'z', 'F', 'G'}
    if not set(kwargs).issubset(known_kwargs):
        raise KeyError('Wrong kwargs: {kwargs}. Should be subset of {known_kwargs}.')
    complicated_stuff(x, y, z, G, F)