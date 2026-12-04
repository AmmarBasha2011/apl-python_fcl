# مكتبة python_fcl للغة APL

مكتبة fcl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fcl`.

## التثبيت

```
عمار مكتبة تحميل python_fcl
```

أو من داخل مشروعك:

```apl
استورد fcl
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fcl`، فلازم تكون متسطبة:

```
pip install python-fcl
```

## الكلمات اللي بتضيفها

**107 عنصراً عربياً** (الدوال: 72، الثوابت: 35).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فكل_فكل_BVH_موديل` | `fcl.fcl.BVHModel` | دالة |
| `فكل_فكل_BVH_موديل_أضف_تريانجل` | `fcl.fcl.BVHModel.addTriangle` | دالة |
| `فكل_فكل_BVH_موديل_أضف_سوب_موديل` | `fcl.fcl.BVHModel.addSubModel` | دالة |
| `فكل_فكل_BVH_موديل_أضف_فيرتيكس` | `fcl.fcl.BVHModel.addVertex` | دالة |
| `فكل_فكل_BVH_موديل_بداية_موديل` | `fcl.fcl.BVHModel.beginModel` | دالة |
| `فكل_فكل_BVH_موديل_بويلد_حالة` | `fcl.fcl.BVHModel.buildState` | دالة |
| `فكل_فكل_BVH_موديل_نهاية_موديل` | `fcl.fcl.BVHModel.endModel` | دالة |
| `فكل_فكل_BVH_موديل_نوم_تريس` | `fcl.fcl.BVHModel.num_tries_` | دالة |
| `فكل_فكل_بلان` | `fcl.fcl.Plane` | دالة |
| `فكل_فكل_بوكس` | `fcl.fcl.Box` | دالة |
| `فكل_فكل_ترانسفورم` | `fcl.fcl.Transform` | دالة |
| `فكل_فكل_ترانسفورم_جلب_ترجمة` | `fcl.fcl.Transform.getTranslation` | دالة |
| `فكل_فكل_ترانسفورم_جلب_روتاتيون` | `fcl.fcl.Transform.getRotation` | دالة |
| `فكل_فكل_ترانسفورم_جلب_كوات_روتاتيون` | `fcl.fcl.Transform.getQuatRotation` | دالة |
| `فكل_فكل_ترانسفورم_ضبط_ترجمة` | `fcl.fcl.Transform.setTranslation` | دالة |
| `فكل_فكل_ترانسفورم_ضبط_روتاتيون` | `fcl.fcl.Transform.setRotation` | دالة |
| `فكل_فكل_ترانسفورم_ضبط_كوات_روتاتيون` | `fcl.fcl.Transform.setQuatRotation` | دالة |
| `فكل_فكل_تريانجل_P` | `fcl.fcl.TriangleP` | دالة |
| `فكل_فكل_ديستانك_فونكتيون` | `fcl.fcl.DistanceFunction` | دالة |
| `فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير` | `fcl.fcl.DynamicAABBTreeCollisionManager` | دالة |
| `فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_امسح` | `fcl.fcl.DynamicAABBTreeCollisionManager.clear` | دالة |
| `فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_جلب_وبجيكتس` | `fcl.fcl.DynamicAABBTreeCollisionManager.getObjects` | دالة |
| `فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_حجم` | `fcl.fcl.DynamicAABBTreeCollisionManager.size` | دالة |
| `فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_حدّث` | `fcl.fcl.DynamicAABBTreeCollisionManager.update` | دالة |
| `فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_ديستانك` | `fcl.fcl.DynamicAABBTreeCollisionManager.distance` | دالة |
| `فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_ريجيستير_وبجيكت` | `fcl.fcl.DynamicAABBTreeCollisionManager.registerObject` | دالة |
| `فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_ريجيستير_وبجيكتس` | `fcl.fcl.DynamicAABBTreeCollisionManager.registerObjects` | دالة |
| `فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_سيتوب` | `fcl.fcl.DynamicAABBTreeCollisionManager.setup` | دالة |
| `فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_كوليد` | `fcl.fcl.DynamicAABBTreeCollisionManager.collide` | دالة |
| `فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_ونريجيستير_وبجيكت` | `fcl.fcl.DynamicAABBTreeCollisionManager.unregisterObject` | دالة |
| `فكل_فكل_ديناميك_AABB_تري_كوليسيون_ماناجير_يمبتي` | `fcl.fcl.DynamicAABBTreeCollisionManager.empty` | دالة |
| `فكل_فكل_سفير` | `fcl.fcl.Sphere` | دالة |
| `فكل_فكل_سيليندير` | `fcl.fcl.Cylinder` | دالة |
| `فكل_فكل_كابسول` | `fcl.fcl.Capsule` | دالة |
| `فكل_فكل_كوليسيون_جيوميتري` | `fcl.fcl.CollisionGeometry` | دالة |
| `فكل_فكل_كوليسيون_جيوميتري_جلب_نود_نوع` | `fcl.fcl.CollisionGeometry.getNodeType` | دالة |
| `فكل_فكل_كوليسيون_جيوميتري_كومبوت_لوكال_AABB` | `fcl.fcl.CollisionGeometry.computeLocalAABB` | دالة |
| `فكل_فكل_كوليسيون_فونكتيون` | `fcl.fcl.CollisionFunction` | دالة |
| `فكل_فكل_كوليسيون_وبجيكت` | `fcl.fcl.CollisionObject` | دالة |
| `فكل_فكل_كوليسيون_وبجيكت_جلب_ترانسفورم` | `fcl.fcl.CollisionObject.getTransform` | دالة |
| `فكل_فكل_كوليسيون_وبجيكت_جلب_ترجمة` | `fcl.fcl.CollisionObject.getTranslation` | دالة |
| `فكل_فكل_كوليسيون_وبجيكت_جلب_روتاتيون` | `fcl.fcl.CollisionObject.getRotation` | دالة |
| `فكل_فكل_كوليسيون_وبجيكت_جلب_كوات_روتاتيون` | `fcl.fcl.CollisionObject.getQuatRotation` | دالة |
| `فكل_فكل_كوليسيون_وبجيكت_جلب_نود_نوع` | `fcl.fcl.CollisionObject.getNodeType` | دالة |
| `فكل_فكل_كوليسيون_وبجيكت_جلب_وبجيكت_نوع` | `fcl.fcl.CollisionObject.getObjectType` | دالة |
| `فكل_فكل_كوليسيون_وبجيكت_ضبط_ترانسفورم` | `fcl.fcl.CollisionObject.setTransform` | دالة |
| `فكل_فكل_كوليسيون_وبجيكت_ضبط_ترجمة` | `fcl.fcl.CollisionObject.setTranslation` | دالة |
| `فكل_فكل_كوليسيون_وبجيكت_ضبط_روتاتيون` | `fcl.fcl.CollisionObject.setRotation` | دالة |
| `فكل_فكل_كوليسيون_وبجيكت_ضبط_كوات_روتاتيون` | `fcl.fcl.CollisionObject.setQuatRotation` | دالة |
| `فكل_فكل_كوليسيون_وبجيكت_هل_فري` | `fcl.fcl.CollisionObject.isFree` | دالة |
| `فكل_فكل_كوليسيون_وبجيكت_هل_وكوبيد` | `fcl.fcl.CollisionObject.isOccupied` | دالة |
| `فكل_فكل_كوليسيون_وبجيكت_هل_ونسيرتين` | `fcl.fcl.CollisionObject.isUncertain` | دالة |
| `فكل_فكل_كون` | `fcl.fcl.Cone` | دالة |
| `فكل_فكل_كونفيكس` | `fcl.fcl.Convex` | دالة |
| `فكل_فكل_هالفسباك` | `fcl.fcl.Halfspace` | دالة |
| `فكل_فكل_وك_تري` | `fcl.fcl.OcTree` | دالة |
| `فكل_فكل_يليبسويد` | `fcl.fcl.Ellipsoid` | دالة |
| `فكل_كوليسيون_بيانات_CCD_سولفير_نوع` | `fcl.collision_data.CCDSolverType` | دالة |
| `فكل_كوليسيون_بيانات_CCD_موتيون_نوع` | `fcl.collision_data.CCDMotionType` | دالة |
| `فكل_كوليسيون_بيانات_GJK_سولفير_نوع` | `fcl.collision_data.GJKSolverType` | دالة |
| `فكل_كوليسيون_بيانات_NODE_TYPE` | `fcl.collision_data.NODE_TYPE` | دالة |
| `فكل_كوليسيون_بيانات_ديستانك_بيانات` | `fcl.collision_data.DistanceData` | دالة |
| `فكل_كوليسيون_بيانات_ديستانك_ريكويست` | `fcl.collision_data.DistanceRequest` | دالة |
| `فكل_كوليسيون_بيانات_ديستانك_نتيجة` | `fcl.collision_data.DistanceResult` | دالة |
| `فكل_كوليسيون_بيانات_كوست_ساورك` | `fcl.collision_data.CostSource` | دالة |
| `فكل_كوليسيون_بيانات_كوليسيون_بيانات` | `fcl.collision_data.CollisionData` | دالة |
| `فكل_كوليسيون_بيانات_كوليسيون_ريكويست` | `fcl.collision_data.CollisionRequest` | دالة |
| `فكل_كوليسيون_بيانات_كوليسيون_نتيجة` | `fcl.collision_data.CollisionResult` | دالة |
| `فكل_كوليسيون_بيانات_كونتاكت` | `fcl.collision_data.Contact` | دالة |
| `فكل_كوليسيون_بيانات_كونتينواوس_كوليسيون_ريكويست` | `fcl.collision_data.ContinuousCollisionRequest` | دالة |
| `فكل_كوليسيون_بيانات_كونتينواوس_كوليسيون_نتيجة` | `fcl.collision_data.ContinuousCollisionResult` | دالة |
| `فكل_كوليسيون_بيانات_وبجيكت_TYPE` | `fcl.collision_data.OBJECT_TYPE` | دالة |
| `فكل_كوليسيون_بيانات_CCD_سولفير_نوع_CCDC_NAIVE` | `fcl.collision_data.CCDSolverType.CCDC_NAIVE` | ثابت |
| `فكل_كوليسيون_بيانات_CCD_سولفير_نوع_CCDC_RAY_شوتينج` | `fcl.collision_data.CCDSolverType.CCDC_RAY_SHOOTING` | ثابت |
| `فكل_كوليسيون_بيانات_CCD_سولفير_نوع_CCDC_كثير_حدود_سولفير` | `fcl.collision_data.CCDSolverType.CCDC_POLYNOMIAL_SOLVER` | ثابت |
| `فكل_كوليسيون_بيانات_CCD_سولفير_نوع_CCDC_كونسيرفاتيف_ادفانسيمينت` | `fcl.collision_data.CCDSolverType.CCDC_CONSERVATIVE_ADVANCEMENT` | ثابت |
| `فكل_كوليسيون_بيانات_CCD_موتيون_نوع_CCDM_SCREW` | `fcl.collision_data.CCDMotionType.CCDM_SCREW` | ثابت |
| `فكل_كوليسيون_بيانات_CCD_موتيون_نوع_CCDM_TRANS` | `fcl.collision_data.CCDMotionType.CCDM_TRANS` | ثابت |
| `فكل_كوليسيون_بيانات_CCD_موتيون_نوع_CCDM_سبلين` | `fcl.collision_data.CCDMotionType.CCDM_SPLINE` | ثابت |
| `فكل_كوليسيون_بيانات_CCD_موتيون_نوع_CCDM_لينير` | `fcl.collision_data.CCDMotionType.CCDM_LINEAR` | ثابت |
| `فكل_كوليسيون_بيانات_GJK_سولفير_نوع_GST_INDEP` | `fcl.collision_data.GJKSolverType.GST_INDEP` | ثابت |
| `فكل_كوليسيون_بيانات_GJK_سولفير_نوع_GST_ليبكد` | `fcl.collision_data.GJKSolverType.GST_LIBCCD` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_BV_AABB` | `fcl.collision_data.NODE_TYPE.BV_AABB` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_BV_OBB` | `fcl.collision_data.NODE_TYPE.BV_OBB` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_BV_RSS` | `fcl.collision_data.NODE_TYPE.BV_RSS` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_BV_كدوب16` | `fcl.collision_data.NODE_TYPE.BV_KDOP16` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_BV_كدوب18` | `fcl.collision_data.NODE_TYPE.BV_KDOP18` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_BV_كدوب24` | `fcl.collision_data.NODE_TYPE.BV_KDOP24` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_BV_وبرس` | `fcl.collision_data.NODE_TYPE.BV_OBBRSS` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_BV_ونكنون` | `fcl.collision_data.NODE_TYPE.BV_UNKNOWN` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_BOX` | `fcl.collision_data.NODE_TYPE.GEOM_BOX` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_CONE` | `fcl.collision_data.NODE_TYPE.GEOM_CONE` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_PLANE` | `fcl.collision_data.NODE_TYPE.GEOM_PLANE` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_تريانجل` | `fcl.collision_data.NODE_TYPE.GEOM_TRIANGLE` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_سفير` | `fcl.collision_data.NODE_TYPE.GEOM_SPHERE` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_سيليندير` | `fcl.collision_data.NODE_TYPE.GEOM_CYLINDER` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_كابسول` | `fcl.collision_data.NODE_TYPE.GEOM_CAPSULE` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_كونفيكس` | `fcl.collision_data.NODE_TYPE.GEOM_CONVEX` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_هالفسباك` | `fcl.collision_data.NODE_TYPE.GEOM_HALFSPACE` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_وكتري` | `fcl.collision_data.NODE_TYPE.GEOM_OCTREE` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_GEOM_يليبسويد` | `fcl.collision_data.NODE_TYPE.GEOM_ELLIPSOID` | ثابت |
| `فكل_كوليسيون_بيانات_NODE_TYPE_NODE_COUNT` | `fcl.collision_data.NODE_TYPE.NODE_COUNT` | ثابت |
| `فكل_كوليسيون_بيانات_وبجيكت_TYPE_OT_BVH` | `fcl.collision_data.OBJECT_TYPE.OT_BVH` | ثابت |
| `فكل_كوليسيون_بيانات_وبجيكت_TYPE_OT_COUNT` | `fcl.collision_data.OBJECT_TYPE.OT_COUNT` | ثابت |
| `فكل_كوليسيون_بيانات_وبجيكت_TYPE_OT_GEOM` | `fcl.collision_data.OBJECT_TYPE.OT_GEOM` | ثابت |
| `فكل_كوليسيون_بيانات_وبجيكت_TYPE_OT_وكتري` | `fcl.collision_data.OBJECT_TYPE.OT_OCTREE` | ثابت |
| `فكل_كوليسيون_بيانات_وبجيكت_TYPE_OT_ونكنون` | `fcl.collision_data.OBJECT_TYPE.OT_UNKNOWN` | ثابت |
