# -*- coding: utf-8 -*-

import system_tests
import unittest

# test needs system_tests.BT.vv['enable_bmff']=1
bSkip = system_tests.BT.verbose_version().get("enable_bmff") != "1"
if bSkip:
    raise unittest.SkipTest("*** requires enable_bmff=1 ***")


class issue_3441_irot_orientation(metaclass=system_tests.CaseMeta):
    """
    Test that HEIF irot (image rotation) box is parsed and exposed as Exif.Image.Orientation.
    See https://github.com/Exiv2/exiv2/issues/3441
    """
    url = "https://github.com/Exiv2/exiv2/issues/3441"
    filename = "$data_path/Sony.HIF"
    if bSkip:
        commands = []
        retval = []
        stdin = []
        stderr = []
        stdout = []
        print("*** test skipped.  requires enable_bmff=1***")
    else:
        commands = [
            # Verify Exif.Image.Orientation is present (synthesized from irot)
            "$exiv2 -g Exif.Image.Orientation $filename",
            # Verify irot angle is shown in structure output
            "$exiv2 -pS $filename 2>&1 | grep irot",
        ]
        retval = [0, 0]
        stderr = ["", ""]
        stdin = ["", ""]
        stdout = [
            # irot=0 maps to EXIF orientation 1 (top, left / Horizontal normal)
            """Exif.Image.Orientation                       Short       1  top, left
""",
            # Structure output should show irot with angle
            """      Exiv2::BmffImage::boxHandler: irot      577->9 angle = 0 (0°)
""",
        ]
