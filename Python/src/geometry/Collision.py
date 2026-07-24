def collides(a,b):

    if a.max_x <= b.min_x:
        return False

    if b.max_x <= a.min_x:
        return False

    if a.max_y <= b.min_y:
        return False

    if b.max_y <= a.min_y:
        return False

    if a.max_z <= b.min_z:
        return False

    if b.max_z <= a.min_z:
        return False

    return True

def inside_pallet(pallet, placement):
    return(
        placement.max_x <= pallet.width
        and
        placement.max_y <= pallet.depth
        and
        placement.max_z <= pallet.height
    )