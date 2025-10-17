# INSTALLING FRAPPE CRM

## 01. Go inside bench folder
```bash
┌──(ricksy㉿Ricksy)-[~/Documents/FRAPPER_PROJECTS]
└─$ source frappe-bench-env/bin/activate
┌──(frappe-bench-env)─(ricksy㉿Ricksy)-[~/Documents/FRAPPER_PROJECTS]
└─$ cd my-bench
```
## 02. Get CRM
```bash
┌──(frappe-bench-env)─(ricksy㉿Ricksy)-[~/Documents/FRAPPER_PROJECTS/my-bench]
└─$ bench get-app crm
```
### Example Output
```bash
┌──(frappe-bench-env)─(ricksy㉿Ricksy)-[~/Documents/FRAPPER_PROJECTS/my-bench]
└─$ bench get-app crm
Getting crm
$ git clone https://github.com/frappe/crm.git  --depth 1 --origin upstream
Cloning into 'crm'...
remote: Enumerating objects: 729, done.
remote: Counting objects: 100% (729/729), done.
remote: Compressing objects: 100% (580/580), done.
remote: Total 729 (delta 195), reused 416 (delta 136), pack-reused 0 (from 0)
Receiving objects: 100% (729/729), 12.53 MiB | 680.00 KiB/s, done.
Resolving deltas: 100% (195/195), done.
Ignoring dependencies of crm. To install dependencies use --resolve-deps
Installing crm
$ /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/env/bin/python -m pip install --quiet --upgrade -e /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/apps/crm 
$ yarn install --check-files
yarn install v1.22.22
[1/4] Resolving packages...
[2/4] Fetching packages...
[3/4] Linking dependencies...
[4/4] Building fresh packages...
success Saved lockfile.
$ cd frontend && yarn install
yarn install v1.22.22
[1/4] Resolving packages...
info There appears to be trouble with your network connection. Retrying...
[2/4] Fetching packages...
info There appears to be trouble with your network connection. Retrying...
[3/4] Linking dependencies...
warning " > @tiptap/extension-paragraph@2.26.1" has unmet peer dependency "@tiptap/core@^2.7.0".
warning " > vite-plugin-pwa@0.15.2" has unmet peer dependency "workbox-build@^6.5.4".
warning " > vite-plugin-pwa@0.15.2" has unmet peer dependency "workbox-window@^6.5.4".
info There appears to be trouble with your network connection. Retrying...
info There appears to be trouble with your network connection. Retrying...
info There appears to be trouble with your network connection. Retrying...
info There appears to be trouble with your network connection. Retrying...
[4/4] Building fresh packages...
Done in 10.14s.
info There appears to be trouble with your network connection. Retrying...
info There appears to be trouble with your network connection. Retrying...
Done in 17.77s.
$ bench build --app crm
✔ Application Assets Linked                                                                                                                                                                                                                   


yarn run v1.22.22
$ node esbuild --production --apps crm --run-build-command
File                                                        Size

 DONE  Total Build Time: 265.264ms


Running build command for crm
$ cd frontend && yarn build
$ vite build --base=/assets/crm/frontend/ && yarn copy-html-entry
[unplugin-vue-components] component "Section"(/home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/apps/crm/frontend/src/components/Section.vue) has naming conflicts with other components, ignored.
vite v4.5.14 building for production...
transforming (117) node_modules/frappe-ui/src/components/KeyboardShortcut.vue
Inter-DisplayRegular.woff2?v=3.19 referenced in /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/apps/crm/frontend/src/index.css didn't resolve at build time, it will remain unchanged to be resolved at runtime
transforming (1367) node_modules/grid-layout-plus/es/helpers/dom.mjs
Inter-DisplayRegular.woff2?v=3.19 referenced in /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/apps/crm/frontend/src/index.css?used&inline didn't resolve at build time, it will remain unchanged to be resolved at runtime
✓ 2392 modules transformed.
Export "ImageExtension" of module "node_modules/frappe-ui/src/components/TextEditor/extensions/image/image-extension.ts" was reexported through module "node_modules/frappe-ui/src/components/TextEditor/extensions/image/index.ts" while both modules are dependencies of each other and will end up in different chunks by current Rollup settings. This scenario is not well supported at the moment as it will produce a circular dependency between chunks and will likely lead to broken execution order.
Either change the import in "node_modules/frappe-ui/src/components/TextEditor/TextEditor.vue?vue&type=script&setup=true&lang.ts" to point directly to the exporting module or reconfigure "output.manualChunks" to ensure these modules end up in the same chunk.
rendering chunks (87)...warnings when minifying css:
▲ [WARNING] A nested style rule cannot start with "li" because it looks like the start of a declaration [css-syntax-error]

    <stdin>:117246:0:
      117246 │ li {
             │ ~~
             ╵ :is(li)

  To start a nested style rule with an identifier, you need to wrap the identifier in ":is(...)" to prevent the rule from being parsed as a declaration.


[frappeui-build-config-plugin] Successfully copied index.html to ../crm/www/crm.html
../crm/public/frontend/registerSW.js                                                               0.17 kB
../crm/public/frontend/manifest.webmanifest                                                        0.73 kB
../crm/public/frontend/assets/frappe-mail-579163d7.svg                                             0.76 kB │ gzip:   0.40 kB
../crm/public/frontend/assets/sparkpost-3d6653ba.webp                                              6.88 kB
../crm/public/frontend/assets/gmail-6497f877.png                                                   7.27 kB
../crm/public/frontend/index.html                                                                  9.66 kB │ gzip:   1.16 kB
../crm/public/frontend/assets/yandex-5e1e6be8.png                                                 13.94 kB
../crm/public/frontend/assets/yahoo-bf2216d3.png                                                  37.26 kB
../crm/public/frontend/assets/Inter-Regular-edd1deaf.woff2                                       100.79 kB
../crm/public/frontend/assets/Inter-Thin-914c3fab.woff2                                          101.16 kB
../crm/public/frontend/assets/Inter-DisplayBlack-b1d4e33d.woff2                                  101.92 kB
../crm/public/frontend/assets/Inter-DisplayThin-b64c173b.woff2                                   102.15 kB
../crm/public/frontend/assets/Inter-ExtraLight-25a4db7c.woff2                                    102.87 kB
../crm/public/frontend/assets/Inter-Light-211445a8.woff2                                         103.27 kB
../crm/public/frontend/assets/Inter-Black-05e55dd7.woff2                                         103.59 kB
../crm/public/frontend/assets/Inter-ExtraBold-8a72efb6.woff2                                     104.99 kB
../crm/public/frontend/assets/Inter-Bold-1dc41a58.woff2                                          105.21 kB
../crm/public/frontend/assets/Inter-Medium-24fb6e39.woff2                                        105.22 kB
../crm/public/frontend/assets/Inter-DisplayLight-e40a858d.woff2                                  105.34 kB
../crm/public/frontend/assets/Inter-DisplayExtraBold-b7cc680a.woff2                              105.36 kB
../crm/public/frontend/assets/Inter-DisplayMedium-12a4a358.woff2                                 105.38 kB
../crm/public/frontend/assets/Inter-SemiBold-51419407.woff2                                      105.40 kB
../crm/public/frontend/assets/Inter-DisplaySemiBold-856fcb49.woff2                               105.56 kB
../crm/public/frontend/assets/Inter-DisplayBold-d9bf35ac.woff2                                   105.57 kB
../crm/public/frontend/assets/Inter-DisplayExtraLight-32095132.woff2                             105.87 kB
../crm/public/frontend/assets/Inter-DisplayItalic-938db435.woff2                                 106.12 kB
../crm/public/frontend/assets/Inter-Italic-dd31ea31.woff2                                        106.55 kB
../crm/public/frontend/assets/Inter-ThinItalic-382fab25.woff2                                    106.64 kB
../crm/public/frontend/assets/Inter-DisplayBlackItalic-d561e8dd.woff2                            107.28 kB
../crm/public/frontend/assets/Inter-DisplayThinItalic-b70f1c61.woff2                             107.44 kB
../crm/public/frontend/assets/Inter-LightItalic-9ea2db78.woff2                                   108.56 kB
../crm/public/frontend/assets/Inter-BlackItalic-4ff7db4a.woff2                                   108.59 kB
../crm/public/frontend/assets/Inter-ExtraLightItalic-f0df46d0.woff2                              109.00 kB
../crm/public/frontend/assets/Inter-DisplayBoldItalic-fef00c57.woff2                             110.20 kB
../crm/public/frontend/assets/Inter-DisplaySemiBoldItalic-5e57e1d2.woff2                         110.39 kB
../crm/public/frontend/assets/Inter-DisplayMediumItalic-8968b5ab.woff2                           110.46 kB
../crm/public/frontend/assets/Inter-BoldItalic-dc0d4194.woff2                                    110.52 kB
../crm/public/frontend/assets/Inter-ExtraBoldItalic-38e71f7c.woff2                               110.52 kB
../crm/public/frontend/assets/Inter-DisplayLightItalic-151e9a11.woff2                            110.56 kB
../crm/public/frontend/assets/Inter-SemiBoldItalic-daa7095c.woff2                                110.64 kB
../crm/public/frontend/assets/Inter-DisplayExtraBoldItalic-e5a5984a.woff2                        110.82 kB
../crm/public/frontend/assets/Inter-MediumItalic-a2db9bea.woff2                                  110.82 kB
../crm/public/frontend/assets/Inter-DisplayExtraLightItalic-8eeb78f4.woff2                       111.11 kB
../crm/public/frontend/assets/outlook-e028ee9b.png                                               220.23 kB
../crm/public/frontend/assets/Inter.var-d30c3bd0.woff2                                           264.24 kB
../crm/public/frontend/assets/Inter-Italic.var-d9f448e3.woff2                                    297.27 kB
../crm/public/frontend/assets/ContactModal-bc1ebfc6.css                                            0.05 kB │ gzip:   0.07 kB
../crm/public/frontend/assets/TaskModal-96d9572b.css                                               0.06 kB │ gzip:   0.08 kB
../crm/public/frontend/assets/CallLogModal-93ea73ec.css                                            0.29 kB │ gzip:   0.17 kB
../crm/public/frontend/assets/useActiveTabManager-adfec769.css                                     0.79 kB │ gzip:   0.33 kB
../crm/public/frontend/assets/view-aab19f4b.css                                                    0.81 kB │ gzip:   0.31 kB
../crm/public/frontend/assets/FieldLayout-1a82494c.css                                             1.24 kB │ gzip:   0.41 kB
../crm/public/frontend/assets/GlobalModals-0d7a842b.css                                            1.42 kB │ gzip:   0.47 kB
../crm/public/frontend/assets/index-d5da4de4.css                                               2,578.82 kB │ gzip: 259.92 kB
../crm/public/frontend/assets/InsertLink-5af23f33.js                                               0.30 kB │ gzip:   0.25 kB │ map:      0.67 kB
../crm/public/frontend/assets/global-df0fb169.js                                                   0.31 kB │ gzip:   0.24 kB │ map:      1.06 kB
../crm/public/frontend/assets/InsertVideo-a298e6cf.js                                              0.32 kB │ gzip:   0.26 kB │ map:      0.73 kB
../crm/public/frontend/assets/description-51294ba8.js                                              0.42 kB │ gzip:   0.30 kB │ map:      1.85 kB
../crm/public/frontend/assets/IndicatorIcon-e598a5b2.js                                            0.42 kB │ gzip:   0.33 kB │ map:      0.80 kB
../crm/public/frontend/assets/settings-3d200933.js                                                 0.45 kB │ gzip:   0.30 kB │ map:      1.31 kB
../crm/public/frontend/assets/organizations-4cfedcd4.js                                            0.46 kB │ gzip:   0.32 kB │ map:      1.57 kB
../crm/public/frontend/assets/Icon-5ea8ab69.js                                                     0.52 kB │ gzip:   0.35 kB │ map:      1.11 kB
../crm/public/frontend/assets/InvalidPage-dc6e948e.js                                              0.56 kB │ gzip:   0.39 kB │ map:      0.95 kB
../crm/public/frontend/assets/LayoutHeader-0e83fd2c.js                                             0.61 kB │ gzip:   0.38 kB │ map:      1.20 kB
../crm/public/frontend/assets/ErrorPage-be87492a.js                                                0.67 kB │ gzip:   0.44 kB │ map:      1.14 kB
../crm/public/frontend/assets/pageMeta-f4148c65.js                                                 0.69 kB │ gzip:   0.47 kB │ map:      3.87 kB
../crm/public/frontend/assets/AvatarIcon-1326b45a.js                                               0.77 kB │ gzip:   0.51 kB │ map:      1.12 kB
../crm/public/frontend/assets/InsertImage-d8ab6362.js                                              0.96 kB │ gzip:   0.60 kB │ map:      2.49 kB
../crm/public/frontend/assets/ArrowUpRightIcon-a48045b8.js                                         0.98 kB │ gzip:   0.59 kB │ map:      1.33 kB
../crm/public/frontend/assets/ContactsIcon-a35b7f09.js                                             1.02 kB │ gzip:   0.56 kB │ map:      1.58 kB
../crm/public/frontend/assets/Email2Icon-7367ee46.js                                               1.07 kB │ gzip:   0.60 kB │ map:      1.42 kB
../crm/public/frontend/assets/DealsIcon-0ae2a034.js                                                1.10 kB │ gzip:   0.72 kB │ map:      1.44 kB
../crm/public/frontend/assets/MarkAsDoneIcon-bf19b5f3.js                                           1.14 kB │ gzip:   0.70 kB │ map:      1.48 kB
../crm/public/frontend/assets/PinIcon-6ba31b22.js                                                  1.15 kB │ gzip:   0.72 kB │ map:      1.48 kB
../crm/public/frontend/assets/MultipleAvatar-1e38e68c.js                                           1.34 kB │ gzip:   0.71 kB │ map:      2.54 kB
../crm/public/frontend/assets/ListFooter-c311c6a1.js                                               1.40 kB │ gzip:   0.74 kB │ map:      3.06 kB
../crm/public/frontend/assets/CommentIcon-dcd1b81f.js                                              1.53 kB │ gzip:   0.89 kB │ map:      1.87 kB
../crm/public/frontend/assets/LinkIcon-946aa01d.js                                                 1.54 kB │ gzip:   0.85 kB │ map:      1.95 kB
../crm/public/frontend/assets/statuses-03a21f46.js                                                 1.56 kB │ gzip:   0.70 kB │ map:      5.45 kB
../crm/public/frontend/assets/CustomActions-3ca87880.js                                            1.65 kB │ gzip:   0.85 kB │ map:      4.38 kB
../crm/public/frontend/assets/Resizer-60bfbb1a.js                                                  1.82 kB │ gzip:   0.84 kB │ map:      4.22 kB
../crm/public/frontend/assets/CameraIcon-be07fd10.js                                               1.82 kB │ gzip:   0.87 kB │ map:      2.17 kB
../crm/public/frontend/assets/TaskIcon-77813250.js                                                 1.83 kB │ gzip:   1.02 kB │ map:      2.17 kB
../crm/public/frontend/assets/PhoneIcon-24ae5012.js                                                1.87 kB │ gzip:   1.06 kB │ map:      2.21 kB
../crm/public/frontend/assets/DetailsIcon-865359c7.js                                              1.94 kB │ gzip:   0.80 kB │ map:      2.28 kB
../crm/public/frontend/assets/helpCenter-edeaf00b.js                                               2.06 kB │ gzip:   0.94 kB │ map:      8.48 kB
../crm/public/frontend/assets/WhatsAppIcon-aced75ec.js                                             2.09 kB │ gzip:   0.92 kB │ map:      2.62 kB
../crm/public/frontend/assets/CalendarIcon-64111ffa.js                                             2.18 kB │ gzip:   0.98 kB │ map:      2.53 kB
../crm/public/frontend/assets/LeadsIcon-798b41b4.js                                                2.26 kB │ gzip:   1.06 kB │ map:      2.60 kB
../crm/public/frontend/assets/LostReasonModal-e57f9c93.js                                          2.32 kB │ gzip:   1.10 kB │ map:      5.14 kB
../crm/public/frontend/assets/EmailAtIcon-bddfee6b.js                                              2.33 kB │ gzip:   1.19 kB │ map:      2.67 kB
../crm/public/frontend/assets/ViewBreadcrumbs-48733fce.js                                          2.45 kB │ gzip:   1.19 kB │ map:      4.98 kB
../crm/public/frontend/assets/Breadcrumbs.vue_vue_type_script_setup_true_lang-9d9340b1.js          2.51 kB │ gzip:   1.13 kB │ map:      6.17 kB
../crm/public/frontend/assets/MobileNotification-ca874570.js                                       2.79 kB │ gzip:   1.36 kB │ map:      6.10 kB
../crm/public/frontend/assets/OrganizationsIcon-bb4b2717.js                                        2.98 kB │ gzip:   1.36 kB │ map:      3.32 kB
../crm/public/frontend/assets/InsertIframe-4ea0f299.js                                             3.12 kB │ gzip:   1.51 kB │ map:      9.35 kB
../crm/public/frontend/assets/OrganizationModal-9170c861.js                                        3.14 kB │ gzip:   1.56 kB │ map:      8.18 kB
../crm/public/frontend/assets/ContactModal-545e91d6.js                                             3.15 kB │ gzip:   1.59 kB │ map:      8.33 kB
../crm/public/frontend/assets/IconPicker-234b4871.js                                               3.21 kB │ gzip:   1.70 kB │ map:      7.24 kB
../crm/public/frontend/assets/FontColor-82bdefa2.js                                                3.38 kB │ gzip:   1.15 kB │ map:      7.56 kB
../crm/public/frontend/assets/notifications-4ca26f35.js                                            3.39 kB │ gzip:   1.55 kB │ map:      5.21 kB
../crm/public/frontend/assets/FileUploader-41142728.js                                             3.71 kB │ gzip:   1.57 kB │ map:     11.21 kB
../crm/public/frontend/assets/LeadModal-37426417.js                                                3.97 kB │ gzip:   1.93 kB │ map:     10.45 kB
../crm/public/frontend/assets/FadedScrollableDiv-4886dced.js                                       4.53 kB │ gzip:   1.64 kB │ map:      7.64 kB
../crm/public/frontend/assets/ContactsListView-126daeca.js                                         4.60 kB │ gzip:   1.91 kB │ map:     10.62 kB
../crm/public/frontend/assets/Contacts-5648f3ae.js                                                 4.72 kB │ gzip:   2.04 kB │ map:      8.57 kB
../crm/public/frontend/assets/Notes-702793c9.js                                                    4.95 kB │ gzip:   2.21 kB │ map:      8.88 kB
../crm/public/frontend/assets/NoteModal-f84f1b9a.js                                                4.98 kB │ gzip:   2.42 kB │ map:      9.48 kB
../crm/public/frontend/assets/DealsListView-b3e149a7.js                                            5.34 kB │ gzip:   2.14 kB │ map:     12.65 kB
../crm/public/frontend/assets/KanbanView-14a0445c.js                                               5.49 kB │ gzip:   2.25 kB │ map:     14.32 kB
../crm/public/frontend/assets/TaskModal-147bf474.js                                                5.71 kB │ gzip:   2.42 kB │ map:     12.93 kB
../crm/public/frontend/assets/TabButtons-f76c36aa.js                                               7.67 kB │ gzip:   3.15 kB │ map:     19.13 kB
../crm/public/frontend/assets/EmailMultiSelect-f582c09a.js                                         8.46 kB │ gzip:   3.70 kB │ map:     18.91 kB
../crm/public/frontend/assets/Organizations-1d384f1f.js                                            8.50 kB │ gzip:   3.26 kB │ map:     18.13 kB
../crm/public/frontend/assets/DateRangePicker.vue_vue_type_script_setup_true_lang-00611185.js      8.98 kB │ gzip:   3.27 kB │ map:     28.19 kB
../crm/public/frontend/assets/CallLogs-6cf5afa7.js                                                 9.16 kB │ gzip:   3.57 kB │ map:     18.33 kB
../crm/public/frontend/assets/Link-0c8c73b6.js                                                     9.21 kB │ gzip:   3.64 kB │ map:     26.16 kB
../crm/public/frontend/assets/event-d017d7e8.js                                                    9.70 kB │ gzip:   4.22 kB │ map:     28.63 kB
../crm/public/frontend/assets/MobileOrganization-78a7d86d.js                                       9.79 kB │ gzip:   3.74 kB │ map:     23.61 kB
../crm/public/frontend/assets/MobileLead-e4d971c6.js                                               9.90 kB │ gzip:   3.81 kB │ map:     22.94 kB
../crm/public/frontend/assets/Contact-ff8b594a.js                                                 10.23 kB │ gzip:   4.01 kB │ map:     26.86 kB
../crm/public/frontend/assets/MobileContact-9599f612.js                                           10.27 kB │ gzip:   4.04 kB │ map:     26.98 kB
../crm/public/frontend/assets/Welcome-2025c5ba.js                                                 10.34 kB │ gzip:   6.85 kB │ map:     12.17 kB
../crm/public/frontend/assets/Organization-76b33e2e.js                                            12.14 kB │ gzip:   4.96 kB │ map:     27.15 kB
../crm/public/frontend/assets/MobileDeal-d6ec1c94.js                                              12.65 kB │ gzip:   4.82 kB │ map:     32.50 kB
../crm/public/frontend/assets/Tasks-1962d217.js                                                   13.87 kB │ gzip:   4.81 kB │ map:     32.25 kB
../crm/public/frontend/assets/ListBulkActions-845bd58c.js                                         14.12 kB │ gzip:   4.98 kB │ map:     35.82 kB
../crm/public/frontend/assets/CallLogModal-f82b7a01.js                                            14.20 kB │ gzip:   5.31 kB │ map:     33.94 kB
../crm/public/frontend/assets/Deal-81099d55.js                                                    14.94 kB │ gzip:   5.62 kB │ map:     38.11 kB
../crm/public/frontend/assets/Lead-3bd6ab1e.js                                                    15.21 kB │ gzip:   5.74 kB │ map:     37.32 kB
../crm/public/frontend/assets/Deals-a65fe867.js                                                   16.84 kB │ gzip:   5.83 kB │ map:     42.84 kB
../crm/public/frontend/assets/EditIcon-6410f9c0.js                                                17.31 kB │ gzip:   6.03 kB │ map:     53.55 kB
../crm/public/frontend/assets/Leads-f93347d6.js                                                   17.44 kB │ gzip:   5.60 kB │ map:     43.53 kB
../crm/public/frontend/assets/view-04f5e333.js                                                    21.67 kB │ gzip:   7.13 kB │ map:     56.45 kB
../crm/public/frontend/assets/DeleteLinkedDocModal-ce32cee5.js                                    22.42 kB │ gzip:   7.27 kB │ map:     57.74 kB
../crm/public/frontend/assets/modals-d8d14493.js                                                  24.63 kB │ gzip:   8.85 kB │ map:     71.27 kB
../crm/public/frontend/assets/ComboboxViewport-5cb27709.js                                        26.56 kB │ gzip:   8.54 kB │ map:    107.20 kB
../crm/public/frontend/assets/MobileLayout-b11157fb.js                                            27.31 kB │ gzip:  10.22 kB │ map:     72.37 kB
../crm/public/frontend/assets/FieldLayout-b36aae6c.js                                             41.29 kB │ gzip:  11.12 kB │ map:    107.75 kB
../crm/public/frontend/assets/Calendar-67f38057.js                                                69.51 kB │ gzip:  22.74 kB │ map:    195.58 kB
../crm/public/frontend/assets/DragVerticalIcon-cf202c09.js                                       108.04 kB │ gzip:  37.87 kB │ map:    477.66 kB
../crm/public/frontend/assets/Dashboard-3f211b1b.js                                              145.23 kB │ gzip:  44.99 kB │ map:    355.80 kB
../crm/public/frontend/assets/DesktopLayout-91e16b6b.js                                          160.83 kB │ gzip:  43.75 kB │ map:    368.44 kB
../crm/public/frontend/assets/ViewControls-861bd2ff.js                                           173.02 kB │ gzip:  58.96 kB │ map:  1,054.39 kB
../crm/public/frontend/assets/TextEditor.vue_vue_type_script_setup_true_lang-b797502f.js         202.49 kB │ gzip:  60.87 kB │ map:    648.98 kB
../crm/public/frontend/assets/index-dd4b042f.js                                                  244.98 kB │ gzip:  50.23 kB │ map:    741.78 kB
../crm/public/frontend/assets/GlobalModals-d1450bff.js                                           265.84 kB │ gzip:  72.49 kB │ map:  1,288.28 kB
../crm/public/frontend/assets/index-ac77defc.js                                                2,358.67 kB │ gzip: 738.29 kB │ map: 11,375.65 kB
../crm/public/frontend/assets/useActiveTabManager-7a8ad366.js                                  2,848.58 kB │ gzip: 313.68 kB │ map:    408.84 kB

(!) Some chunks are larger than 500 kBs after minification. Consider:
- Using dynamic import() to code-split the application
- Use build.rollupOptions.output.manualChunks to improve chunking: https://rollupjs.org/configuration-options/#output-manualchunks
- Adjust chunk size limit for this warning via build.chunkSizeWarningLimit.

PWA v0.15.2
mode      generateSW
precache  103 entries (1893.83 KiB)
files generated
  ../crm/public/frontend/sw.js.map
  ../crm/public/frontend/sw.js
  ../crm/public/frontend/workbox-06233651.js.map
  ../crm/public/frontend/workbox-06233651.js
warnings
  assets/index-ac77defc.js is 2.37 MB, and won't be precached. Configure maximumFileSizeToCacheInBytes to change this limit.
  assets/index-d5da4de4.css is 2.58 MB, and won't be precached. Configure maximumFileSizeToCacheInBytes to change this limit.
  assets/useActiveTabManager-7a8ad366.js is 2.85 MB, and won't be precached. Configure maximumFileSizeToCacheInBytes to change this limit.

✓ built in 1m 37s
$ cp ../crm/public/frontend/index.html ../crm/www/crm.html
Done in 101.81s.
Compiling translations for crm
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/cs/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/ru/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/pt/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/zh/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/pt_BR/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/it/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/tr/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/bs/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/nb/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/pl/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/eo/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/vi/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/es/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/da/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/de/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/sr/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/hu/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/hr/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/sr_CS/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/ta/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/fr/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/id/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/ar/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/nl/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/fa/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/sv/LC_MESSAGES/crm.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/th/LC_MESSAGES/crm.mo
INFO: A newer version of bench is available: 5.25.9 → 5.25.11
```

## 04. Install CRM
```bash
┌──(frappe-bench-env)─(ricksy㉿Ricksy)-[~/Documents/FRAPPER_PROJECTS/my-bench]
└─$ bench --site ecosteam.local install-app crm    

Installing crm...
Updating DocTypes for crm           : [========================================] 100%
* Installing Custom Fields in Email Template
* Installing Custom Fields in Assignment Rule
Updating Dashboard for crm
```
### OR
For a new project, you what to create a new site and in it you need to have CRM
```bash
bench new-site sitename.localhost --install-app crm
```

#### **What it does:**

* **Creates a new site** called `sitename.localhost`.
* **Installs the `crm` app** **at the same time** as site creation.

#### **Use case:**

* Use this when you're setting up a **brand new site** and want to **install the app during creation**.


## 05. Login
```bash
bench browse ecosteam.local --user Administrator
```
The command, logs you in automatically as the Administrator user, so you don't have to enter login credentials manually

```bash
┌──(frappe-bench-env)─(ricksy㉿Ricksy)-[~/Documents/FRAPPER_PROJECTS/my-bench]
└─$ bench browse ecosteam.local --user Administrator
Login URL: http://ecosteam.local:8000/app?sid=2eaf3080cbb0f9104b72cb9baa9d4f600dad059c868a9d512a24586f
Opening in existing browser session.
```