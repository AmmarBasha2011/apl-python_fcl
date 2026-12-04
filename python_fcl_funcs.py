"""مولّد تلقائياً — مكتبة python_fcl لـ APL.

مكتبة fcl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fcl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_FCL_FUNCS = {
    "فكل_فكل_BVH_موديل": "fcl.fcl.BVHModel",
    "فكل_فكل_BVH_موديل_أضف_تريانجل": "fcl.fcl.BVHModel.addTriangle",
    "فكل_فكل_BVH_موديل_أضف_سوب_موديل": "fcl.fcl.BVHModel.addSubModel",
    "فكل_فكل_BVH_موديل_أضف_فيرتيكس": "fcl.fcl.BVHModel.addVertex",
    "فكل_فكل_BVH_موديل_بداية_موديل": "fcl.fcl.BVHModel.beginModel",
    "فكل_فكل_BVH_موديل_بويلد_حالة": "fcl.fcl.BVHModel.buildState",
    "فكل_فكل_BVH_موديل_نهاية_موديل": "fcl.fcl.BVHModel.endModel",
    "فكل_فكل_BVH_موديل_نوم_تريس": "fcl.fcl.BVHModel.num_tries_",
    "فكل_فكل_بلان": "fcl.fcl.Plane",
    "فكل_فكل_بوكس": "fcl.fcl.Box",
    "فكل_فكل_ترانسفورم": "fcl.fcl.Transform",
    "فكل_فكل_ترانسفورم_جلب_ترجمة": "fcl.fcl.Transform.getTranslation",
    "فكل_فكل_ترانسفورم_جلب_روتاتيون": "fcl.fcl.Transform.getRotation",
    "فكل_فكل_ترانسفورم_جلب_كوات_روتاتيون": "fcl.fcl.Transform.getQuatRotation",
    "فكل_فكل_ترانسفورم_ضبط_ترجمة": "fcl.fcl.Transform.setTranslation",
    "فكل_فكل_ترانسفورم_ضبط_روتاتيون": "fcl.fcl.Transform.setRotation",
    "فكل_فكل_ترانسفورم_ضبط_كوات_روتاتيون": "fcl.fcl.Transform.setQuatRotation",
    "فكل_فكل_تريانجل_P": "fcl.fcl.TriangleP",
    "فكل_فكل_ديستانك_فونكتيون": "fcl.fcl.DistanceFunction",
    "فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير": "fcl.fcl.DynamicAABBTreeCollisionManager",
    "فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_امسح": "fcl.fcl.DynamicAABBTreeCollisionManager.clear",
    "فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_جلب_وبجيكتس": "fcl.fcl.DynamicAABBTreeCollisionManager.getObjects",
    "فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_حجم": "fcl.fcl.DynamicAABBTreeCollisionManager.size",
    "فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_حدّث": "fcl.fcl.DynamicAABBTreeCollisionManager.update",
    "فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_ديستانك": "fcl.fcl.DynamicAABBTreeCollisionManager.distance",
    "فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_ريجيستير_وبجيكت": "fcl.fcl.DynamicAABBTreeCollisionManager.registerObject",
    "فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_ريجيستير_وبجيكتس": "fcl.fcl.DynamicAABBTreeCollisionManager.registerObjects",
    "فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_سيتوب": "fcl.fcl.DynamicAABBTreeCollisionManager.setup",
    "فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_كوليد": "fcl.fcl.DynamicAABBTreeCollisionManager.collide",
    "فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_ونريجيستير_وبجيكت": "fcl.fcl.DynamicAABBTreeCollisionManager.unregisterObject",
    "فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_يمبتي": "fcl.fcl.DynamicAABBTreeCollisionManager.empty",
    "فكل_فكل_سفير": "fcl.fcl.Sphere",
    "فكل_فكل_سيليندير": "fcl.fcl.Cylinder",
    "فكل_فكل_كابسول": "fcl.fcl.Capsule",
    "فكل_فكل_كوليسيون_جيوميتري": "fcl.fcl.CollisionGeometry",
    "فكل_فكل_كوليسيون_جيوميتري_جلب_نود_نوع": "fcl.fcl.CollisionGeometry.getNodeType",
    "فكل_فكل_كوليسيون_جيوميتري_كومبوت_لوكال_AABB": "fcl.fcl.CollisionGeometry.computeLocalAABB",
    "فكل_فكل_كوليسيون_فونكتيون": "fcl.fcl.CollisionFunction",
    "فكل_فكل_كوليسيون_وبجيكت": "fcl.fcl.CollisionObject",
    "فكل_فكل_كوليسيون_وبجيكت_جلب_ترانسفورم": "fcl.fcl.CollisionObject.getTransform",
    "فكل_فكل_كوليسيون_وبجيكت_جلب_ترجمة": "fcl.fcl.CollisionObject.getTranslation",
    "فكل_فكل_كوليسيون_وبجيكت_جلب_روتاتيون": "fcl.fcl.CollisionObject.getRotation",
    "فكل_فكل_كوليسيون_وبجيكت_جلب_كوات_روتاتيون": "fcl.fcl.CollisionObject.getQuatRotation",
    "فكل_فكل_كوليسيون_وبجيكت_جلب_نود_نوع": "fcl.fcl.CollisionObject.getNodeType",
    "فكل_فكل_كوليسيون_وبجيكت_جلب_وبجيكت_نوع": "fcl.fcl.CollisionObject.getObjectType",
    "فكل_فكل_كوليسيون_وبجيكت_ضبط_ترانسفورم": "fcl.fcl.CollisionObject.setTransform",
    "فكل_فكل_كوليسيون_وبجيكت_ضبط_ترجمة": "fcl.fcl.CollisionObject.setTranslation",
    "فكل_فكل_كوليسيون_وبجيكت_ضبط_روتاتيون": "fcl.fcl.CollisionObject.setRotation",
    "فكل_فكل_كوليسيون_وبجيكت_ضبط_كوات_روتاتيون": "fcl.fcl.CollisionObject.setQuatRotation",
    "فكل_فكل_كوليسيون_وبجيكت_هل_فري": "fcl.fcl.CollisionObject.isFree",
    "فكل_فكل_كوليسيون_وبجيكت_هل_وكوبيد": "fcl.fcl.CollisionObject.isOccupied",
    "فكل_فكل_كوليسيون_وبجيكت_هل_ونسيرتين": "fcl.fcl.CollisionObject.isUncertain",
    "فكل_فكل_كون": "fcl.fcl.Cone",
    "فكل_فكل_كونفيكس": "fcl.fcl.Convex",
    "فكل_فكل_هالفسباك": "fcl.fcl.Halfspace",
    "فكل_فكل_وك_تري": "fcl.fcl.OcTree",
    "فكل_فكل_يليبسويد": "fcl.fcl.Ellipsoid",
    "فكل_كوليسيون_بيانات_CCD_سولفير_نوع": "fcl.collision_data.CCDSolverType",
    "فكل_كوليسيون_بيانات_CCD_موتيون_نوع": "fcl.collision_data.CCDMotionType",
    "فكل_كوليسيون_بيانات_GJK_سولفير_نوع": "fcl.collision_data.GJKSolverType",
    "فكل_كوليسيون_بيانات_NODE_TYPE": "fcl.collision_data.NODE_TYPE",
    "فكل_كوليسيون_بيانات_ديستانك_بيانات": "fcl.collision_data.DistanceData",
    "فكل_كوليسيون_بيانات_ديستانك_ريكويست": "fcl.collision_data.DistanceRequest",
    "فكل_كوليسيون_بيانات_ديستانك_نتيجة": "fcl.collision_data.DistanceResult",
    "فكل_كوليسيون_بيانات_كوست_ساورك": "fcl.collision_data.CostSource",
    "فكل_كوليسيون_بيانات_كوليسيون_بيانات": "fcl.collision_data.CollisionData",
    "فكل_كوليسيون_بيانات_كوليسيون_ريكويست": "fcl.collision_data.CollisionRequest",
    "فكل_كوليسيون_بيانات_كوليسيون_نتيجة": "fcl.collision_data.CollisionResult",
    "فكل_كوليسيون_بيانات_كونتاكت": "fcl.collision_data.Contact",
    "فكل_كوليسيون_بيانات_كونتينواوس_كوليسيون_ريكويست": "fcl.collision_data.ContinuousCollisionRequest",
    "فكل_كوليسيون_بيانات_كونتينواوس_كوليسيون_نتيجة": "fcl.collision_data.ContinuousCollisionResult",
    "فكل_كوليسيون_بيانات_وبجيكت_TYPE": "fcl.collision_data.OBJECT_TYPE",
}

PYTHON_FCL_CONSTS = {
    "فكل_كوليسيون_بيانات_CCD_سولفير_نوع_CCDC_NAIVE": "fcl.collision_data.CCDSolverType.CCDC_NAIVE",
    "فكل_كوليسيون_بيانات_CCD_سولفير_نوع_CCDC_RAY_شوتينج": "fcl.collision_data.CCDSolverType.CCDC_RAY_SHOOTING",
    "فكل_كوليسيون_بيانات_CCD_سولفير_نوع_CCDC_كثير_حدود_سولفير": "fcl.collision_data.CCDSolverType.CCDC_POLYNOMIAL_SOLVER",
    "فكل_كوليسيون_بيانات_CCD_سولفير_نوع_CCDC_كونسيرفاتيف_ادفانسيمينت": "fcl.collision_data.CCDSolverType.CCDC_CONSERVATIVE_ADVANCEMENT",
    "فكل_كوليسيون_بيانات_CCD_موتيون_نوع_CCDM_SCREW": "fcl.collision_data.CCDMotionType.CCDM_SCREW",
    "فكل_كوليسيون_بيانات_CCD_موتيون_نوع_CCDM_TRANS": "fcl.collision_data.CCDMotionType.CCDM_TRANS",
    "فكل_كوليسيون_بيانات_CCD_موتيون_نوع_CCDM_سبلين": "fcl.collision_data.CCDMotionType.CCDM_SPLINE",
    "فكل_كوليسيون_بيانات_CCD_موتيون_نوع_CCDM_لينير": "fcl.collision_data.CCDMotionType.CCDM_LINEAR",
    "فكل_كوليسيون_بيانات_GJK_سولفير_نوع_GST_INDEP": "fcl.collision_data.GJKSolverType.GST_INDEP",
    "فكل_كوليسيون_بيانات_GJK_سولفير_نوع_GST_ليبكد": "fcl.collision_data.GJKSolverType.GST_LIBCCD",
    "فكل_كوليسيون_بيانات_NODE_TYPE_BV_AABB": "fcl.collision_data.NODE_TYPE.BV_AABB",
    "فكل_كوليسيون_بيانات_NODE_TYPE_BV_OBB": "fcl.collision_data.NODE_TYPE.BV_OBB",
    "فكل_كوليسيون_بيانات_NODE_TYPE_BV_RSS": "fcl.collision_data.NODE_TYPE.BV_RSS",
    "فكل_كوليسيون_بيانات_NODE_TYPE_BV_كدوب16": "fcl.collision_data.NODE_TYPE.BV_KDOP16",
    "فكل_كوليسيون_بيانات_NODE_TYPE_BV_كدوب18": "fcl.collision_data.NODE_TYPE.BV_KDOP18",
    "فكل_كوليسيون_بيانات_NODE_TYPE_BV_كدوب24": "fcl.collision_data.NODE_TYPE.BV_KDOP24",
    "فكل_كوليسيون_بيانات_NODE_TYPE_BV_وبرس": "fcl.collision_data.NODE_TYPE.BV_OBBRSS",
    "فكل_كوليسيون_بيانات_NODE_TYPE_BV_ونكنون": "fcl.collision_data.NODE_TYPE.BV_UNKNOWN",
    "فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_BOX": "fcl.collision_data.NODE_TYPE.GEOM_BOX",
    "فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_CONE": "fcl.collision_data.NODE_TYPE.GEOM_CONE",
    "فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_PLANE": "fcl.collision_data.NODE_TYPE.GEOM_PLANE",
    "فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_تريانجل": "fcl.collision_data.NODE_TYPE.GEOM_TRIANGLE",
    "فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_سفير": "fcl.collision_data.NODE_TYPE.GEOM_SPHERE",
    "فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_سيليندير": "fcl.collision_data.NODE_TYPE.GEOM_CYLINDER",
    "فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_كابسول": "fcl.collision_data.NODE_TYPE.GEOM_CAPSULE",
    "فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_كونفيكس": "fcl.collision_data.NODE_TYPE.GEOM_CONVEX",
    "فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_هالفسباك": "fcl.collision_data.NODE_TYPE.GEOM_HALFSPACE",
    "فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_وكتري": "fcl.collision_data.NODE_TYPE.GEOM_OCTREE",
    "فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_يليبسويد": "fcl.collision_data.NODE_TYPE.GEOM_ELLIPSOID",
    "فكل_كوليسيون_بيانات_NODE_TYPE_NODE_COUNT": "fcl.collision_data.NODE_TYPE.NODE_COUNT",
    "فكل_كوليسيون_بيانات_وبجيكت_TYPE_OT_BVH": "fcl.collision_data.OBJECT_TYPE.OT_BVH",
    "فكل_كوليسيون_بيانات_وبجيكت_TYPE_OT_COUNT": "fcl.collision_data.OBJECT_TYPE.OT_COUNT",
    "فكل_كوليسيون_بيانات_وبجيكت_TYPE_OT_GEOM": "fcl.collision_data.OBJECT_TYPE.OT_GEOM",
    "فكل_كوليسيون_بيانات_وبجيكت_TYPE_OT_وكتري": "fcl.collision_data.OBJECT_TYPE.OT_OCTREE",
    "فكل_كوليسيون_بيانات_وبجيكت_TYPE_OT_ونكنون": "fcl.collision_data.OBJECT_TYPE.OT_UNKNOWN",
}

IMPORT_MODULES = ['fcl', 'fcl.collision_data', 'fcl.fcl']
IMPORT_CHECK = r"(?<![\w.])(?:fcl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_FCL_HELP = [
    "# python_fcl - مكتبة fcl للغة APL",
]

_PYTHON_FCL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_fcl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_FCL_CONSTS:
        return PYTHON_FCL_CONSTS[word]
    if word in PYTHON_FCL_FUNCS:
        return PYTHON_FCL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_FCL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_FCL_TOKEN.sub(_python_fcl_replace, text)
