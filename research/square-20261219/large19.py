"""Additional rank certificate for row I, r=7. About 11 GiB peak memory on the test machine."""
from flint import ctx
import fixed19


if __name__=="__main__":
    ctx.threads=4
    fixed19.det.configure(4)
    fixed19.fixed(4,7,(109,(1013,507),(1021,916),47))
