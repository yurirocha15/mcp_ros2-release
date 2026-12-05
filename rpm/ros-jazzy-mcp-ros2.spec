%bcond_without tests
%bcond_without weak_deps

%global __os_install_post %(echo '%{__os_install_post}' | sed -e 's!/usr/lib[^[:space:]]*/brp-python-bytecompile[[:space:]].*$!!g')
%global __provides_exclude_from ^/opt/ros/jazzy/.*$
%global __requires_exclude_from ^/opt/ros/jazzy/.*$

%global __cmake_in_source_build 1

Name:           ros-jazzy-mcp-ros2
Version:        0.1.0
Release:        1%{?dist}%{?release_suffix}
Summary:        ROS mcp_ros2 package

License:        Apache-2.0
URL:            https://index.ros.org/p/mcp_ros2/#jazzy
Source0:        %{name}-%{version}.tar.gz

Requires:       ros-jazzy-action-msgs
Requires:       ros-jazzy-ament-index-cpp >= 1.8.3
Requires:       ros-jazzy-diagnostic-msgs
Requires:       ros-jazzy-geometry-msgs
Requires:       ros-jazzy-lifecycle-msgs
Requires:       ros-jazzy-mcp-cpp-sdk
Requires:       ros-jazzy-nav-msgs
Requires:       ros-jazzy-rcl
Requires:       ros-jazzy-rcl-action
Requires:       ros-jazzy-rcl-interfaces
Requires:       ros-jazzy-rclcpp
Requires:       ros-jazzy-rclcpp-action >= 28.1.18
Requires:       ros-jazzy-rcpputils
Requires:       ros-jazzy-rmw
Requires:       ros-jazzy-ros2bag
Requires:       ros-jazzy-ros2launch
Requires:       ros-jazzy-ros2run
Requires:       ros-jazzy-rosbag2-interfaces
Requires:       ros-jazzy-rosbag2-storage-default-plugins
Requires:       ros-jazzy-rosidl-runtime-c
Requires:       ros-jazzy-rosidl-runtime-cpp
Requires:       ros-jazzy-rosidl-typesupport-cpp
Requires:       ros-jazzy-rosidl-typesupport-introspection-cpp
Requires:       ros-jazzy-sensor-msgs
Requires:       ros-jazzy-tf2
Requires:       ros-jazzy-tf2-ros
Requires:       ros-jazzy-ros-workspace
BuildRequires:  boost-devel
BuildRequires:  boost-python%{python3_pkgversion}-devel
BuildRequires:  json-devel
BuildRequires:  openssl-devel
BuildRequires:  ros-jazzy-action-msgs
BuildRequires:  ros-jazzy-ament-cmake
BuildRequires:  ros-jazzy-ament-index-cpp >= 1.8.3
BuildRequires:  ros-jazzy-diagnostic-msgs
BuildRequires:  ros-jazzy-geometry-msgs
BuildRequires:  ros-jazzy-lifecycle-msgs
BuildRequires:  ros-jazzy-mcp-cpp-sdk
BuildRequires:  ros-jazzy-nav-msgs
BuildRequires:  ros-jazzy-rcl
BuildRequires:  ros-jazzy-rcl-action
BuildRequires:  ros-jazzy-rcl-interfaces
BuildRequires:  ros-jazzy-rclcpp
BuildRequires:  ros-jazzy-rclcpp-action >= 28.1.18
BuildRequires:  ros-jazzy-rcpputils
BuildRequires:  ros-jazzy-rmw
BuildRequires:  ros-jazzy-rosidl-runtime-c
BuildRequires:  ros-jazzy-rosidl-runtime-cpp
BuildRequires:  ros-jazzy-rosidl-typesupport-cpp
BuildRequires:  ros-jazzy-rosidl-typesupport-introspection-cpp
BuildRequires:  ros-jazzy-sensor-msgs
BuildRequires:  ros-jazzy-tf2
BuildRequires:  ros-jazzy-tf2-ros
BuildRequires:  zlib-devel
BuildRequires:  ros-jazzy-ros-workspace
Provides:       %{name}-devel = %{version}-%{release}
Provides:       %{name}-doc = %{version}-%{release}
Provides:       %{name}-runtime = %{version}-%{release}

%if 0%{?with_tests}
BuildRequires:  ros-jazzy-ament-cmake-gtest
BuildRequires:  ros-jazzy-example-interfaces
BuildRequires:  ros-jazzy-launch
BuildRequires:  ros-jazzy-rclcpp-lifecycle
BuildRequires:  ros-jazzy-std-msgs
BuildRequires:  ros-jazzy-test-msgs
%endif

%description
An MCP server for ROS 2: it lets AI agents inspect a running ROS 2 system and
act on it, as a node of its own. Topics, services, actions, parameters and
transforms of any installed interface type, as JSON.

%prep
%autosetup -p1

%build
# In case we're installing to a non-standard location, look for a setup.sh
# in the install tree and source it.  It will set things like
# CMAKE_PREFIX_PATH, PKG_CONFIG_PATH, and PYTHONPATH.
if [ -f "/opt/ros/jazzy/setup.sh" ]; then . "/opt/ros/jazzy/setup.sh"; fi
mkdir -p .obj-%{_target_platform} && cd .obj-%{_target_platform}
%cmake3 \
    -UINCLUDE_INSTALL_DIR \
    -ULIB_INSTALL_DIR \
    -USYSCONF_INSTALL_DIR \
    -USHARE_INSTALL_PREFIX \
    -ULIB_SUFFIX \
    -DCMAKE_INSTALL_PREFIX="/opt/ros/jazzy" \
    -DAMENT_PREFIX_PATH="/opt/ros/jazzy" \
    -DCMAKE_PREFIX_PATH="/opt/ros/jazzy" \
    -DSETUPTOOLS_DEB_LAYOUT=OFF \
%if !0%{?with_tests}
    -DBUILD_TESTING=OFF \
%endif
    ..

%make_build

%install
# In case we're installing to a non-standard location, look for a setup.sh
# in the install tree and source it.  It will set things like
# CMAKE_PREFIX_PATH, PKG_CONFIG_PATH, and PYTHONPATH.
if [ -f "/opt/ros/jazzy/setup.sh" ]; then . "/opt/ros/jazzy/setup.sh"; fi
%make_install -C .obj-%{_target_platform}

%if 0%{?with_tests}
%check
# Look for a Makefile target with a name indicating that it runs tests
TEST_TARGET=$(%__make -qp -C .obj-%{_target_platform} | sed "s/^\(test\|check\):.*/\\1/;t f;d;:f;q0")
if [ -n "$TEST_TARGET" ]; then
# In case we're installing to a non-standard location, look for a setup.sh
# in the install tree and source it.  It will set things like
# CMAKE_PREFIX_PATH, PKG_CONFIG_PATH, and PYTHONPATH.
if [ -f "/opt/ros/jazzy/setup.sh" ]; then . "/opt/ros/jazzy/setup.sh"; fi
CTEST_OUTPUT_ON_FAILURE=1 \
    %make_build -C .obj-%{_target_platform} $TEST_TARGET || echo "RPM TESTS FAILED"
else echo "RPM TESTS SKIPPED"; fi
%endif

%files
/opt/ros/jazzy

%changelog
* Sat Dec 05 2026 Yuri Rocha <yuri@yurirocha.com> - 0.1.0-1
- Autogenerated by Bloom

