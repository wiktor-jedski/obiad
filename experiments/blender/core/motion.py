"""Frame-based transforms, easing and visibility for editable Blender timelines."""


def key(obj, frame, loc=None, rot=None):
    for prop, value in (('location', loc), ('rotation_euler', rot)):
        if value is not None:
            setattr(obj, prop, value)
            obj.keyframe_insert(data_path=prop, frame=frame)


def ease(frame, start, end):
    t = min(1., max(0., (frame-start)/(end-start)))
    return t*t*(3-2*t)


def scale_at(obj, frame, xyz):
    obj.scale = xyz
    obj.keyframe_insert(data_path='scale', frame=frame)


def hidden_at(obj, frame, hidden):
    obj.hide_render = obj.hide_viewport = hidden
    obj.keyframe_insert(data_path='hide_render', frame=frame)
    obj.keyframe_insert(data_path='hide_viewport', frame=frame)
