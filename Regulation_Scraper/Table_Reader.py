from bs4 import BeautifulSoup
import pandas as pd

html_string = """
<table class="code" frame="border" rules="all">
                    <tbody>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="3" valign="middle">
                       <span class="bold">
                        OCCUPANCY CLASSIFICATION
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="10" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        TYPE OF CONSTRUCTION
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       <span class="bold">
                        SEE FOOTNOTES
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="2" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        TYPE I
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="2" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        TYPE II
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="2" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        TYPE III
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        TYPE IV
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="2" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        TYPE V
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        A
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        B
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        A
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        B
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        A
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        B
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        HT
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        A
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        B
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       A, B, E, F, M, S, U
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       NS
                       <sup>
                        b
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       160
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       55
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       55
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       50
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       40
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       180
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       75
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       75
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       70
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       60
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       H-1, H-2, H-3, H-5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       NS
                       <sup>
                        c, d
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       160
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       55
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       55
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       50
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       40
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       S
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       H-4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       NS
                       <sup>
                        c, d
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       160
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       55
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       55
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       50
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       40
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       180
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       75
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       75
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       70
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       60
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       I-1 Condition 1, I-3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       NS
                       <sup>
                        d, e
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       160
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       55
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       55
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       50
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       40
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       180
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       75
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       75
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       70
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       60
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       I-1 Condition 2, I-2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       NS
                       <sup>
                        d, e, f
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       160
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       55
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       55
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       50
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       40
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       180
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       I-4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       NS
                       <sup>
                        d, g
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       160
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       55
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       55
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       50
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       40
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       180
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       75
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       75
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       70
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       60
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="4" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        R
                        <sup>
                         h
                        </sup>
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       NS
                       <sup>
                        d
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       160
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       55
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       55
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       65
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       50
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       40
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        S13D
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        50
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        40
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        S13R
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        60
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       180
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       75
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       75
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       85
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       70
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       60
                      </td>
                     </tr>
                    </tbody>
                   </table>
"""


html_string = """
<table class="code" frame="border" rules="all">
                    <tbody>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="3" valign="middle">
                       <span class="bold">
                        OCCUPANCY CLASSIFICATION
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="10" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        TYPE OF CONSTRUCTION
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       <span class="bold">
                        SEE FOOTNOTES
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="2" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        TYPE I
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="2" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        TYPE II
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="2" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        TYPE III
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        TYPE IV
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="2" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        TYPE V
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        A
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        B
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        A
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        B
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        A
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        B
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        HT
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        A
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="middle">
                       <span class="bold">
                        B
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       A-1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       1
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       6
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       A-2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       11
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       1
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       12
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       A-3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       11
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       1
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       12
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       A-4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       11
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       1
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       12
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       A-5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       B
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       11
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       12
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       6
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       6
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       6
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       E
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       1
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       6
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       F-1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       11
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       1
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       12
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       F-2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       11
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       12
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       6
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       6
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       H-1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                       <sup>
                        c, d
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       NP
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       H-2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                       <sup>
                        c, d
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       H-3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                       <sup>
                        c, d
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       6
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       H-4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                       <sup>
                        c, d
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       7
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       8
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       6
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       6
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       6
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       H-5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                       <sup>
                        c, d
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       I-1 Condition 1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                       <sup>
                        d, e
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       9
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       10
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       I-1 Condition 2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                       <sup>
                        d, e
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       9
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       10
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       I-2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                       <sup>
                        d, f
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       NP
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       NP
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       I-3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                       <sup>
                        d, e
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       1
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       I-4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                       <sup>
                        d, g
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       1
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       6
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       M
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       11
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       1
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       12
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="3" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        R-1
                        <sup>
                         h
                        </sup>
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                       <sup>
                        d
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       11
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        S13R
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        3
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       12
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="3" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        R-2
                        <sup>
                         h
                        </sup>
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                       <sup>
                        d
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       11
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        S13R
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        3
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       12
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="4" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        R-3
                        <sup>
                         h
                        </sup>
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                       <sup>
                        d
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       11
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="3" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="3" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="3" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="3" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="3" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        3
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        3
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        S13D
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        3
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        3
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        S13R
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       12
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="4" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        R-4
                        <sup>
                         h
                        </sup>
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                       <sup>
                        d
                       </sup>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       11
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="3" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="3" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="3" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="3" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="3" valign="middle">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        3
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        2
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        S13D
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        3
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        2
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        S13R
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        4
                       </span>
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       <span class="changed_ICC" title="Technical code changes from previous edition of the I-Codes are shown in blue text">
                        3
                       </span>
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       12
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       S-1
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       11
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       1
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       12
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       S-2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       11
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       12
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       6
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                     </tr>
                     <tr>
                      <td align="left" class="box_table" colspan="" data-enable-highlight="1" rowspan="2" valign="middle">
                       U
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       NS
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       1
                      </td>
                     </tr>
                     <tr>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       S
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       UL
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       6
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       4
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       5
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       3
                      </td>
                      <td align="center" class="box_table" colspan="" data-enable-highlight="1" rowspan="" valign="top">
                       2
                      </td>
                     </tr>
                    </tbody>
                   </table>
"""

# Convert HTML table to DataFrame
df_list = pd.read_html(html_string)  # Returns a list of tables
for val in df_list:
    print(val.to_string())
    print("!@#!@#!@#!@#!@#")

# # Parse the HTML
# soup = BeautifulSoup(html_string, "html.parser")
#
# # Extract table
# table = soup.find("table")
#
# # Extract headers
# headers = [header.text.strip() for header in table.find_all("th")]
#
# # Extract rows
# data = []
# for row in table.find_all("tr")[1:]:  # Skip header row
#     cols = row.find_all("td")
#     cols = [col.text.strip() for col in cols]
#     data.append(cols)
#
# # Convert to DataFrame
# df = pd.DataFrame(data, columns=headers)
#
# # Display the DataFrame
# print(df)
