# pypurs: raw
def mkFn0(fn):
    def _f():
        return fn(None)

    return _f


def _mk_fn(n):
    def _mk(fn):
        def _wrapped(*args):
            cur = fn
            for i in range(n):
                cur = cur(args[i])
            return cur

        return _wrapped

    return _mk


def runFn0(fn):
    return fn()


def _run_fn(n):
    def _run(fn):
        def _collect(acc):
            if len(acc) == n:
                return fn(*acc)
            return lambda x: _collect([*acc, x])

        return _collect([])

    return _run


mkFn2 = _mk_fn(2)
mkFn3 = _mk_fn(3)
mkFn4 = _mk_fn(4)
mkFn5 = _mk_fn(5)
mkFn6 = _mk_fn(6)
mkFn7 = _mk_fn(7)
mkFn8 = _mk_fn(8)
mkFn9 = _mk_fn(9)
mkFn10 = _mk_fn(10)

runFn2 = _run_fn(2)
runFn3 = _run_fn(3)
runFn4 = _run_fn(4)
runFn5 = _run_fn(5)
runFn6 = _run_fn(6)
runFn7 = _run_fn(7)
runFn8 = _run_fn(8)
runFn9 = _run_fn(9)
runFn10 = _run_fn(10)
